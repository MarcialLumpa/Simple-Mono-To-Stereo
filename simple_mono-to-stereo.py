import ffmpeg
from pathlib import Path
import sys

def mono_to_stereo(input_file, output_file):

    
    ffmpeg.input(str(input_file)).output(str(output_file),vcodec="copy",acodec="aac", ac=2).run()
        
if len(sys.argv)!=5:
    print("Please Supply 5 Arguments")
    print("Supply: script.py -source <path> -output <path>")
    sys.exit(1)

print("Mono-to-Stereo v1.0")

video_path = None
output_path = None 


for i in range(1, len(sys.argv)):

    if sys.argv[i] == "-source":
        video_path = Path(sys.argv[i+1])

    if sys.argv[i] == "-output":
        output_path = Path(sys.argv[i+1])

if video_path is None or output_path is None:
    print("Please Supply A Valid Path")
    sys.exit(1)

mono_to_stereo(video_path,output_path)

#verificar se o path existe
#verificar se é um file
#handle o output com mkdir 
#Normalizar o path .resolve()
#adicionar validacao de file extension .suffix()
#auto gen output name