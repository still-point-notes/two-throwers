set -eu
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
python repair_read.py "$1" qwen > qwen-repair.log
python repair_read.py "$2" smol > smol-repair.log
python repair_read.py "$3" large > large-repair.log
