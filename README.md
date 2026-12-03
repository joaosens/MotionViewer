# 🎬 MotionViewer — Extrator de Curvas de Movimento (Easing)

Ferramenta em Python para rastreamento visual de objetos em vídeos de referência e extração automática de curvas de movimento normalizadas (`0.0` a `1.0`). Projetada para alimentar engines de geração/edição de vídeo por IA, motion design e interpolação de keyframes.

---

## ✨ Funcionalidades

- **Seleção Nativa de Arquivos:** Abre o explorador de arquivos do sistema para carregar vídeos nos formatos `.mp4`, `.mov`, `.avi`, `.mkv` e `.webm`.
- **Rastreamento de Alta Precisão:** Utiliza o algoritmo **CSRT** (*Channel and Spatial Reliability Tracker*) do OpenCV para acompanhar o centroide `(x, y)` do objeto quadro a quadro.
- **Normalização Universal (`0.0` → `1.0`):** Converte coordenadas absolutas em pixels e timestamps para uma escala normalizada independente de resolução ou FPS.
- **Exportação Pronta para Engines e IA:**
  - `curva_movimento.png`: Gráfico visual comparando a evolução temporal dos eixos `X` e `Y`.
  - `motion_curve.json`: Estrutura de dados leve e limpa para aproximação matemática (`cubic-bezier`) ou injeção direta em pipelines de animação (Remotion, GSAP, FFmpeg, MoviePy).

---

## 🛠️ Pré-requisitos

- **Python 3.10+** (Testado no Python 3.12)
- Sistema operacional com suporte a interface gráfica (Windows/macOS/Linux com X11/Wayland) para seleção de ROI e visualização de gráficos.

---

## 🚀 Instalação

1. **Clone ou acesse a pasta do projeto:**
   ```bash
   cd MotionViewer
   ```

2. **Crie e ative um ambiente virtual (`.venv`):**
   * **Windows (PowerShell):**
     ```powershell
     py -3.12 -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Instale as dependências:**
   ```bash
   pip install opencv-contrib-python matplotlib numpy
   ```
   > **Nota:** Certifique-se de não ter o pacote `opencv-python` padrão instalado no mesmo ambiente para evitar conflitos de módulos com o `opencv-contrib-python`.

---

## 💻 Como Usar

1. Execute o script principal:
   ```bash
   python motion_viewer.py
   ```
2. **Escolha o vídeo:** Na janela que abrir, selecione o arquivo de referência desejado.
3. **Selecione o alvo (ROI):** No primeiro quadro exibido, clique e arraste o mouse formando um retângulo ao redor do elemento que deseja rastrear e pressione **`ENTER`** ou **`ESPAÇO`** (pressione `C` para cancelar).
4. **Aguarde o processamento:** Ao finalizar, o gráfico será exibido na tela e os arquivos de saída serão salvos automaticamente no diretório raiz do projeto.

---

## 📦 Formato de Saída (`motion_curve.json`)

Os dados exportados seguem o padrão normalizado de tempo (`t`) e deslocamento (`x`, `y`):

```json
[
  {
    "t": 0.0,
    "x": 0.0,
    "y": 0.0
  },
  {
    "t": 0.027,
    "x": 0.0412,
    "y": 0.0185
  },
  {
    "t": 1.0,
    "x": 1.0,
    "y": 1.0
  }
]
```

---

## 📂 Estrutura do Projeto

```text
MotionViewer/
├── .venv/                 # Ambiente virtual Python
├── motion_viewer.py       # Script principal de rastreamento e exportação
├── curva_movimento.png    # Gráfico gerado após a execução
├── motion_curve.json      # Dados normalizados gerados após a execução
└── README.md              # Documentação do projeto
```
