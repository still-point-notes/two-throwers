set -eu
export OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=1
python support_read.py "$1" qwen >qwen-support.log
python support_read.py "$3" large >large-support.log
python support_read.py "$2" smol >smol-support.log
