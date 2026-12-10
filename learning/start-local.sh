#!/usr/bin/env bash
set -euo pipefail
umask 077
[[ $(id -u) -ne 0 ]]
here="$(cd "$(dirname "$0")/.." && pwd)"
project="$HOME/.local/share/physics-learning-demo"
private="$project/private"
pgctl=$(find /usr/lib/postgresql -maxdepth 3 -name pg_ctl -type f | sort -V | tail -1)
[[ -n "$pgctl" ]] || { echo "PostgreSQL tools are required."; exit 1; }
pgbin=${pgctl%/*}
pg="$project/pgdata"
port=55482
mkdir -p "$project/socket" "$private"
chmod 700 "$project" "$project/socket" "$private"
if [[ ! -s "$pg/PG_VERSION" ]]; then "$pgbin/initdb" -D "$pg" --auth-local=peer --auth-host=reject --encoding=UTF8 --locale=C >/dev/null; fi
if ! "$pgbin/pg_ctl" -D "$pg" status >/dev/null; then "$pgbin/pg_ctl" -D "$pg" -l "$project/pg.log" -o "-c listen_addresses='' -k '$project/socket' -p $port" -w start >/dev/null; fi
export PGHOST="$project/socket" PGPORT="$port"
if [[ $("$pgbin/psql" -XAt -d postgres -c "SELECT count(*) FROM pg_database WHERE datname='physics_learning_demo'") == 0 ]]; then
 "$pgbin/createdb" physics_learning_demo
fi
export PHYSICS_HUB_DEMO=1
export PHYSICS_LEARNING_DB="postgresql://$(id -un)@localhost:$port/physics_learning_demo?host=$project/socket"
if [[ -z ${PHYSICS_HUB_TEACHER_KEY:-} && -f "$private/momentum-key.html" ]]; then
  export PHYSICS_HUB_TEACHER_KEY="$private/momentum-key.html"
fi
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$here/target}"
export CARGO_BUILD_JOBS=2
cd "$here"
cargo_bin="$(command -v cargo || true)"
[[ -n "$cargo_bin" ]] || cargo_bin="$HOME/.cargo/bin/cargo"
"$cargo_bin" build --locked --bin learning_hub
exec "$CARGO_TARGET_DIR/debug/learning_hub"
