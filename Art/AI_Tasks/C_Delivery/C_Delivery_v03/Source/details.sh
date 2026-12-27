set -e
export OUT="$PWD/Preview"
blender -b CDL_Studio_v03.blend --python-exit-code 1 -P Source/clay.py -- Hero,65,6 OldHero,65,6
SAMPLES=6 SIZE=75 blender -b CDL_S03_v03.blend --python-exit-code 1 -P Source/shots.py -- 36Eye 37Eye
