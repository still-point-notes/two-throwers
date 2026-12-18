set -eu
export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 OMP_WAIT_POLICY=PASSIVE
python rest_record.py "$1" qwen >qwen-rest.log
python rest_record.py "$2" smol >smol-rest.log
python rest_record.py "$3" large >large-rest.log
