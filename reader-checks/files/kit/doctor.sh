set -eu
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1
for stage in practice field; do
  if test "$stage" = field; then
    python clinic.py
    sha256sum *-practice.jsonl prescriptions.json doctor.sha256 > before-field.sha256
  fi
  python doctor_record.py "$1" qwen "$stage" > qwen-$stage.log
  python doctor_record.py "$2" smol "$stage" > smol-$stage.log
  python doctor_record.py "$3" large "$stage" > large-$stage.log
done
