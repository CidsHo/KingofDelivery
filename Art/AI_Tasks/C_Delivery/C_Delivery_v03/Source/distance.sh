set -e
export OUT="$PWD/Preview"
blender -b CDL_Studio_v03.blend --python-exit-code 1 -P Source/render.py -- 1m,55,6 Old1m,55,6 3m,55,4 Old3m,55,4 6m,55,4 Old6m,55,4
