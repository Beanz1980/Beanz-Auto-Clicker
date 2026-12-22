# Beanz-Auto-Clicker
A simple auto clicker. F6 is used for start and pause. Esc is used to quit the program. The terminal will prompt you to enter the interval IN BETWEEN CLICKS (not clicks per second) as well as which mouse button you want to click. Then you're off to the races.

The demo for this project is located [here](https://beanz1980.github.io/Beanz-Auto-Clicker/)

![Demo](images/image.jpg)

## Use on Linux
This project was made and tested on a Linux machine (Arch btw). Note that this project won't work on Wayland. The steps to use are as follows:

1. Download the Linux version (clicker-ubuntu-22.04)
2. In your terminal cd into downloads, unzip the file if necessary, and click away

```bash
cd ~/Downloads #or wherever your computer downloaded it
unzip clicker-ubuntu-22.04.zip
chmod +x clicker-ubuntu-22.04
./clicker-ubuntu-22.04
```

## Use on Mac
Note: will not run on an Intel Mac

1. Download the Mac version (clicker-macos-15)
2. In your terminal, cd into downloads and run the program

```bash
cd ~/Downloads #or wherever it downloaded to
chmod +x clicker-macos-15
xattr -d com.apple.quarentine clicker-macos-15
./clicker-macos-15

#or run it with options: 
#   X = seconds between clicks
#   Y = left, right, or middle
./clicker-macos-15 --delay X --button Y
```

3. But Mac is difficult and you must keep going. It is going to block any programs from controlling your mouse and reading key presses until you let it. Go to:

System Settings → Privacy & Security → Accessibility → add/enable Terminal

System Settings → Privacy & Security → Input Monitoring → add/enable Terminal

4. And now you should be good to go!
5. If it doesn't seem to be working after canging the settings, restart the terminal

## Use on Windows

1. Download the Windows version (clicker-windows-latest)
2. Extract if in a .zip format, if already in .exe continue
3. Double click the .exe file to run it. Alternatively you can run it from terminal with:

```bash
cd $HOME\Downloads
#   X = seconds between clicks
#   Y = left, right, or middle
.\clicker-windows-latest.exe --delay X --button Y
```
4. It is likely windows protections will trigger just like they do with any new file. You'll just have to click "run anyway" or run the file as an administrator

## Notable

If you pause the clicker it will stop clicking after a few minutes of being inactive

As noted above the Linux version does not work on Wayland

As noted above the Mac version does not work on Intel based Mac's

AI assistance was used in this project
