import subprocess

input_file = 'input.mp4'
output_file = 'output_h264.mp4'

command = [
    'ffmpeg',
    '-i', input_file,
    '-c:v', 'libx264',      # 비디오 코덱: H.264
    '-preset', 'medium',    # 속도: ultrafast ~ veryslow
    '-crf', '23',           # 화질 조절: 18~28 (낮을수록 고화질)
    '-c:a', 'aac',          # 오디오 코덱
    '-b:a', '128k',
    output_file
]

subprocess.run(command, shell=True, check=True)