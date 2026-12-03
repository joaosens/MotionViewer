import json
import os
import tkinter as tk
from tkinter import filedialog
import cv2
import matplotlib.pyplot as plt

# 1. Abre a janela do Windows para você escolher o vídeo
root = tk.Tk()
root.withdraw()  # Esconde a janelinha vazia do tkinter
root.attributes("-topmost", True)  # Garante que a janela abra na frente de tudo

video_path = filedialog.askopenfilename(
    title="Selecione o vídeo de referência",
    filetypes=[
        ("Arquivos de Vídeo", "*.mp4 *.mov *.avi *.mkv *.webm"),
        ("Todos os arquivos", "*.*"),
    ],
)

if not video_path:
  print("Nenhum vídeo selecionado. Encerrando.")
  exit()

base_dir = os.path.dirname(os.path.abspath(__file__))

cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0

ret, frame = cap.read()
if not ret or frame is None:
  raise RuntimeError("Não foi possível ler o vídeo selecionado.")

# 2. Abre o primeiro frame para você desenhar um quadrado no objeto e apertar ENTER
bbox = cv2.selectROI(
    "Arraste o mouse no objeto e aperte ENTER", frame, fromCenter=False
)
cv2.destroyAllWindows()

if bbox == (0, 0, 0, 0):
  print("Nenhuma área selecionada. Encerrando.")
  exit()

# Compatível com OpenCV 4 e 5
tracker = (
    cv2.TrackerCSRT.create()
    if hasattr(cv2, "TrackerCSRT")
    else cv2.TrackerCSRT_create()
)
tracker.init(frame, bbox)

positions = []
frame_idx = 0

print("Rastreando movimento, aguarde...")

while True:
  ret, frame = cap.read()
  if not ret or frame is None:
    break
  ok, box = tracker.update(frame)
  if ok:
    cx = box[0] + box[2] / 2.0
    cy = box[1] + box[3] / 2.0
    positions.append(
        {"frame": frame_idx, "t": round(frame_idx / fps, 4), "x": cx, "y": cy}
    )
  frame_idx += 1

cap.release()


def normalize(vals):
  v_min, v_max = min(vals), max(vals)
  return [
      round((v - v_min) / (v_max - v_min), 4) if v_max != v_min else 0.0
      for v in vals
  ]


t_norm = normalize([p["t"] for p in positions])
x_norm = normalize([p["x"] for p in positions])
y_norm = normalize([p["y"] for p in positions])

# 3. Salva o gráfico visual e o JSON na pasta do projeto
grafico_path = os.path.join(base_dir, "curva_movimento.png")
json_path = os.path.join(base_dir, "motion_curve.json")

plt.figure(figsize=(8, 4))
plt.plot(t_norm, x_norm, label="Progresso X (0 a 1)", linewidth=2)
plt.plot(t_norm, y_norm, label="Progresso Y (0 a 1)", linewidth=2)
plt.title("Curva de Movimento Normalizada (Easing)")
plt.xlabel("Tempo Normalizado (0 -> 1)")
plt.ylabel("Deslocamento Normalizado (0 -> 1)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig(grafico_path, dpi=150)
plt.show()  # Já abre o gráfico na tela assim que terminar!

motion_data = [
    {"t": t, "x": x, "y": y} for t, x, y in zip(t_norm, x_norm, y_norm)
]
with open(json_path, "w") as f:
  json.dump(motion_data, f, indent=2)

print(f"Pronto! {len(positions)} frames rastreados.")
print(f"Gráfico salvo em: {grafico_path}")
print(f"JSON salvo em: {json_path}")
