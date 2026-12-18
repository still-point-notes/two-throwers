set -eu
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
python ladder_read.py "$1" qwen > qwen-ladder.log
python ladder_read.py "$2" smol > smol-ladder.log
