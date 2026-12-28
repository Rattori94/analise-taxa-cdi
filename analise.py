import subprocess
import sys


def main():
    subprocess.run(['py', '-3.9', 'extracao.py'], check=True)

    subprocess.run(
        ['py', '-3.9', 'visualizacao.py', sys.argv[1]],
        check=True
    )


if __name__ == '__main__':
    main()