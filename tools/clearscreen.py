import subprocess as subPro

def main() -> None:
	clear_screen = subPro.call("clear")
	return clear_screen

if __name__ == '__main__':
    main()
