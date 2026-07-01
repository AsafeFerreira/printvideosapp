import os
import subprocess

VIDEO = "video.mp4"
PASTA_SAIDA = "frames"

os.makedirs(PASTA_SAIDA, exist_ok=True)

print("Extraindo imagens...")

comando = [
    "ffmpeg",
    "-i", VIDEO,
    "-vf", "fps=10",  # 1 frame a cada 0,1 segundo
    "-start_number", "0",
    os.path.join(PASTA_SAIDA, "frame_%05d.jpg"),
]

subprocess.run(comando, check=True)

salvos = len([
    nome for nome in os.listdir(PASTA_SAIDA)
    if nome.lower().endswith(".jpg")
])

print()
print("Pronto!")
print(f"Foram extraídas {salvos} imagens.")
