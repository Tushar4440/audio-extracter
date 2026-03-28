import subprocess
import os

# listing audio type which to download
def list_audio_streams(input_file):
    command=["ffmpeg", "-i", input_file]
    result = subprocess.run(command, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    output = result.stderr   #ffmpeg prints stream info to stderr

    streams=[]
    for line in output.splitlines():
        if "Audio:" in line:
            streams.append(line.strip())
    return streams

def extract_audio(input_file, stream_index=0, output_format="m4a"):

    #* Ensures output folder exists *#
    os.makedirs("outputs", exist_ok=True) 

    #* Get filename without extension *#
    base = os.path.splitext(os.path.basename(input_file))[0] 
    output_file = f"outputs/{base}_track{stream_index}.{output_format}"

    #! FFmpeg commands 

    command = [
        "ffmpeg", "-i", input_file,
        "-map", f"0:a:{stream_index}",  # select specific audio track
        "-vn",  # remove video
        "-c:a", "aac",             # universal codec
        "-b:a", "256k",            # high quality
        "-movflags", "+faststart", # better compatibility
        output_file
    ]
    subprocess.run(command)

    return output_file