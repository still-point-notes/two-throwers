set -eu
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
python layout_read.py "$1" qwen confirm >qwen-confirm.log
python layout_read.py "$3" large confirm >large-confirm.log
for step in first24 middle24; do
   python layout_read.py "$2" smol "$step" > "smol-$step.log"
   python layout_read.py "$1" qwen "$step" > "qwen-$step.log"
done
