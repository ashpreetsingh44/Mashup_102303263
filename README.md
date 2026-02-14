# Mashup Application

Name : Ashpreet Singh

Roll no : 102303263

This project implements a Mashup application as part of the assignment.

## Program 1: Command Line Mashup

Program 1 is a command-line Python program that creates an audio mashup using YouTube videos of a given singer.

The program performs the following operations:
- Downloads N YouTube videos related to the specified singer.
- Converts the downloaded videos into audio files.
- Cuts the first Y seconds from each audio file.
- Merges all trimmed audio files into a single output audio file.

The program is executed using the following command:

python <RollNumber>.py <SingerName> <NumberOfVideos> <AudioDuration> <OutputFileName>

Example:

python 102303263.py "Arijit Singh" 25 35 output.mp3

Constraints:
- Number of videos must be greater than 10.
- Audio duration must be greater than 20 seconds.
- The program checks input parameters and handles invalid inputs.

## Program 2: Web Application Link

The web-based mashup service corresponding to this project is deployed at the following link:

https://102303263.vercel.app
