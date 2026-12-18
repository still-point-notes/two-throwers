set -eu
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
python mirror_read.py "$1" qwen > qwen-hint.log
python mirror_read.py "$2" smol > smol-hint.log
