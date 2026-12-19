import sys


def cprintf(cond, fmt="", *args):
    # stampa solo se cond e' vera
    if cond:
        if args:
            if len(args) == 1 and isinstance(args[0], tuple):
                sys.stdout.write(fmt % args[0])
            else:
                sys.stdout.write(fmt % args)
        else:
            sys.stdout.write(str(fmt))
        sys.stdout.flush()


if __name__ == "__main__":
    cprintf(True, "test cprintf: %d + %d = %d\n", 2, 3, 5)
