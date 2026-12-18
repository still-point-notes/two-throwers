set -eu
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
q=$1; s=$2; l=$3
record() {
   if test -e "$2-$3.done"; then return; fi
   python record.py "$1" "$2" "$3" >"$2-$3.log"
   touch "$2-$3.done"
}
if ! test -e new.json; then python pages.py; fi
record "$q" qwen screen
if ! test -e count.json; then
  python count.py || { test $? -eq 15; record "$q" qwen extend; python count.py extend; }
fi
record "$q" qwen paired
record "$s" smol paired
record "$l" large paired
record "$q" qwen old24
record "$q" qwen sum24
record "$q" qwen full
record "$s" smol sum24
record "$s" smol lookup24
record "$l" large old24
record "$s" smol old24
