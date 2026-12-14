
<img width="1420" height="586" alt="Captura de pantalla 2026-12-14 a las 12 22 47 p  m" src="https://github.com/user-attachments/assets/8ce990bb-1c2b-4002-a3a7-4d42b0e6d66b" />


# Analizador de CVs

Aplicación en Streamlit que evalúa currículums en PDF frente a la descripción de un puesto, usando LangChain y el modelo `gpt-4o-mini` de OpenAI.

## Requisitos

- Python 3.10 o superior
- Una [clave de API de OpenAI](https://platform.openai.com/api-keys) (el uso de la API tiene coste)

## Instalación

```bash
git clone https://github.com/marianaflorencia855-ux/cv_analyzer.git
cd cv_analyzer

python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate

pip install streamlit langchain-core langchain-openai pydantic PyPDF2
```

## Configuración

Define tu clave de API en la terminal donde vayas a lanzar la aplicación:

```bash
export OPENAI_API_KEY="tu-clave"        # En PowerShell: $env:OPENAI_API_KEY="tu-clave"
```

No escribas la clave en el código ni la subas al repositorio.

## Ejecución

Desde la carpeta del proyecto:

```bash
streamlit run app.py
```

La aplicación se abre en <http://localhost:8501>.

## Uso

1. Sube el CV del candidato en PDF. Debe tener texto seleccionable; los documentos escaneados como imagen no se pueden leer.
2. Revisa o sustituye la descripción del puesto.
3. Pulsa **Analizar Candidato**.

El texto del CV y la descripción del puesto se envían a OpenAI para su análisis. Ten en cuenta que un CV contiene datos personales.

## Estructura

```
app.py                      Punto de entrada
ui/streamlit_ui.py          Interfaz
services/pdf_processor.py   Extracción de texto del PDF
services/cv_evaluator.py    Evaluación con el modelo
models/cv_model.py          Esquema del resultado
prompts/cv_prompts.py       Prompts
```

El prompt del sistema está orientado a una vacante doctoral sobre polarización política. Para evaluar otro tipo de puesto, edita [prompts/cv_prompts.py](prompts/cv_prompts.py), no solo la descripción en la interfaz.
