# Beanz-Auto-Clicker
A simple auto clicker. F6 is used for start and pause. Esc is used to quit the program. The terminal will prompt you to enter the interval IN BETWEEN CLICKS (not clicks per second) as well as which mouse button you want to click. Then you're off to the races.

## Use on Linux
This project was made and tested on a Linux machine (Arch btw). The steps to use are as follows:

1. Download the Linux version (clicker-ubuntu-22.04)
2. In your terminal cd into downloads, unzip the file, and click away

```bash
cd ~/Downloads #or wherever your computer downloaded it
unzip clicker-ubuntu-22.04.zip
chmod clicker-ubuntu-22.04
./clicker-ubuntu-22.04
```

## Use on Mac
Note: will not run on an Intel Mac

1. Download the Mac version (clicker-macos-latest)
2. In your terminal, cd into downloads and run the program

```bash
cd ~/Downloads #or wherever it downloaded to
chmod +x clicker-macos-latest
xattr -d com.apple.quarentine clicker-macos-latest
./clicker-macos-latest

#or run it with options replacing "X" with seconds in between clicks and "Y" with left, right, or center depending on which button you want pressed
./clicker-macos-latest --delay X --button Y
```

3. But Mac is difficult and you must keep going. It is going to block any programs from controlling your mouse and reading key presses until you let it. Go to:

System Settings → Privacy & Security → Accessibility → add/enable Terminal

System Settings → Privacy & Security → Input Monitoring → add/enable Terminal

4. And now you should be good to go!

## Use on Windows

1. Download the Windows version (clicker-windows-latest)
2. Extract if in a .zip fromat, if already in .exe continue
3. Double click the .exe file to run it. Alternativeley you can run it from terminal with:

```bash
cd $HOME\Downloads
.\clicker-windows-latest.exe --delay X --button Y