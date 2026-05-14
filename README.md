# Mono-to-Stereo Converter

A simple python script that converts mono audio tracks into stereo using FFmpeg

## Features 

- Converts mono audio to stereo  (`2 channels`)
- Keeps the original video stream without re-encoding 
- Uses AAC audio codec
- Simple command-line Interface
- Built with python and FFmpeg

---

## Requirements

- Python 3.8+
- FFmpeg installed on your system
	- pip install ffmpeg-python

## Usage 

- python script.py -source input.mp4 -output output.mp4

## Arguments

- -source -> Path to the input video/audio
- -output -> Path for the converted output file

## Working

- This script uses FFmpeg to copy the original video stream without re-encoding
- Converts audio stream to AAC (Advanced Audio Encoding == MP4 )
- Forces the audio channel count to 2 making it stereo

## Future Improvements

-  Check if input path exists
- Validate if the source is a file
- Automatically create output directories
- Normalize paths using .resolve
- Validate supported file extensions
- Auto-generate output filenames
- Better error handling
- Progress bar support

## Author 

Marcial Lumpa
