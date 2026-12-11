import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INP = '/input'
OUT = '/output'


def main():
    os.makedirs(INP, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    for name in os.listdir(INP):
        os.remove(os.path.join(INP, name))
    for name in os.listdir(OUT):
        os.remove(os.path.join(OUT, name))

    shutil.copyfile(os.path.join(HERE, 'sample.txt'),
                    os.path.join(INP, 'sample.in'))

    subprocess.run([sys.executable, os.path.join(HERE, 'main.py')], check=True)

    with open(os.path.join(OUT, 'sample.out')) as f:
        got = f.read().strip()

    expected = '8'
    if got == expected:
        print(f'PASS {got}')
    else:
        print(f'FAIL {got} (expected {expected})')


if __name__ == '__main__':
    main()
