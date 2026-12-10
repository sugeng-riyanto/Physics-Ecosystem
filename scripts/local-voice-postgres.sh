#!/usr/bin/env bash
# Source this script as the local app owner, never as root.
set -euo pipefail
[[ $(id -u) -ne 0 ]]
pgctl=$(find /usr/lib/postgresql -maxdepth 3 -name pg_ctl -type f | sort -V | tail -1)
[[ -n "$pgctl" ]] || { echo 'Install PostgreSQL server in the dedicated local environment.' >&2; return 1; }
pgbin=${pgctl%/*}
root="$HOME/.local/share/physics-voice-pg"
port=55471
umask 077
mkdir -p "$root/socket"
chmod 700 "$root" "$root/socket"
if [[ ! -s "$root/data/PG_VERSION" ]]; then
  "$pgbin/initdb" -D "$root/data" --auth-local=peer --auth-host=reject --encoding=UTF8 --locale=C >/dev/null
fi
if ! "$pgbin/pg_ctl" -D "$root/data" status >/dev/null; then
  "$pgbin/pg_ctl" -D "$root/data" -l "$root/pg.log" -o "-c listen_addresses='' -k '$root/socket' -p $port" -w start >/dev/null
fi
if [[ $("$pgbin/psql" -XAt -h "$root/socket" -p "$port" -d postgres -c "SELECT count(*) FROM pg_database WHERE datname='physics_voice'") == 0 ]]; then
  "$pgbin/createdb" -h "$root/socket" -p "$port" physics_voice
fi
export VOICE_DATABASE_URL="postgresql://$(id -un)@localhost:$port/physics_voice?host=$root/socket"
