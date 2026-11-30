'''
This program prints stdin (or the files named on the command line) to the screen.

It reads the input in small fixed-size chunks instead of all at once,
so it uses O(1) memory no matter how large (or endless) the input is.
'''
import sys

CHUNK_SIZE = 64 * 1024  # how many bytes to hold in memory at a time

def cat(file):
    while True:
        chunk = file.read(CHUNK_SIZE)
        if not chunk:  # empty chunk means we reached the end of the input
            break
        sys.stdout.buffer.write(chunk)
    sys.stdout.buffer.flush()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        for filename in sys.argv[1:]:
            with open(filename, "rb") as f:
                cat(f)
    else:
        cat(sys.stdin.buffer)
