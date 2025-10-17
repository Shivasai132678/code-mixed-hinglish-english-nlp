# # Hinglish to English Translation & Normalization Project

This project demonstrates a complete pipeline for translating code-mixed Hinglish text into English using a state-of-the-art large language model from the Hugging Face ecosystem. The notebook includes text normalization, model fine-tuning, and evaluation steps to ensure high-quality translations.

## Features

- **Text Normalization**: Cleans noisy Hinglish text by removing social media artifacts like mentions, hashtags, and URLs.
- **Fine-Tuning**: Fine-tunes the `facebook/nllb-200-distilled-600M` model on a code-mixed dataset to improve its performance on Hinglish.
- **Batch Translation**: Implements an efficient batch translation function for processing multiple sentences at once.
- **GPU Acceleration**: Automatically detects and uses available GPUs (NVIDIA CUDA or Apple Silicon MPS) for faster training and inference.
- **Evaluation**: Measures translation quality using industry-standard metrics: BLEU and ROUGE.

## Technologies Used

- Python 3.x
- PyTorch
- Hugging Face `transformers`
- Hugging Face `datasets`
- Scikit-learn
- Pandas
- Jupyter Notebook

## Setup and Installation

It is highly recommended to use a virtual environment to manage project dependencies and avoid conflicts.

### 1. Create and Activate a Virtual Environment

Open a terminal in the project's root directory and run the following commands:

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate the environment (on macOS/Linux)
source .venv/bin/activate
```

### 2. Install Dependencies

With the virtual environment activated, install the required packages from the `requirements.txt` file:

```bash
pip install -r requirements.txt
```

## How to Run the Project

The entire workflow is contained within the `hinglish_to_english_reordered copy.ipynb` Jupyter notebook.

1.  **Launch VS Code and open the project folder.**
2.  **Select the Kernel**: Open the notebook and click the kernel selector in the top-right corner. Choose the Python interpreter from your `.venv` virtual environment.
3.  **Run the Cells**: Execute the notebook cells in order from top to bottom. The notebook will guide you through:
    - Installing and importing libraries.
    - Loading the dataset.
    - Normalizing the Hinglish text.
    - Splitting the data into training, validation, and test sets.
    - Loading the pre-trained model and tokenizer.
    - Fine-tuning the model on the training data.
    - Evaluating the fine-tuned model's performance.
    - Translating new Hinglish sentences into English.

## Project Structure

```
.
├── .gitignore
├── README.md
├── data/
│   └── raw/
│       └── bilingual_text/
│           └── English-Hindi code-mixed parallel corpus.csv
├── hinglish_to_english_reordered copy.ipynb
├── requirements.txt
└── ... (other project files)
```

-   **`hinglish_to_english_reordered copy.ipynb`**: The main Jupyter Notebook containing all the code.
-   **`data/`**: Contains the raw dataset.
-   **`requirements.txt`**: Lists all Python dependencies.
-   **`.gitignore`**: Specifies files and directories to be ignored by Git.
-   **`README.md`**: This file.


