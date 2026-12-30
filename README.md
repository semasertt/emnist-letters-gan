# Deep Learning Project 2: Handwritten letters with a GAN

In this project we make a **GAN** (Generative Adversarial Network) that draws handwritten letters.
We use the **EMNIST Letters** dataset (28x28 grey images, letters A to Z).

## Goals

| Part | What the model does | Result |
|---|---|---|
| Data | Load and prepare the images | Done |
| Basic GAN | Makes random letters | Done: draws all 26 letters |
| Conditional GAN | Makes the letter that the user chooses | Done: 86% correct letters |
| One-shot GAN | Makes a new letter from only one example | Done: 70% correct for X, Y and Z (not in training) |

"Correct" means that our classifier reads the letter we asked for. It reads 92% of the real test letters correctly.

## Files

| File | What is inside |
|---|---|
| `gan.ipynb` | **Final notebook**: all parts, comparison and conclusion (works alone, no other file needed) |
| `gan.html` | The final notebook with all outputs, to read in a browser |
| `common.py` | Shared code for the work files (the same code is also inside `gan.ipynb`) |
| `part1_basic_gan.ipynb` | Work file for Part 1 |
| `part2_conditional_gan.ipynb` | Work file for Part 2 |
| `part3_oneshot_gan.ipynb` | Work file for Part 3 |
| `PLAN.md` | Our team plan (in Turkish) |

## How to run

1. Install Python 3.10.
2. Install PyTorch. With an NVIDIA GPU:
   ```
   pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
   ```
   Without a GPU:
   ```
   pip install torch torchvision
   ```
3. Install the other tools:
   ```
   pip install matplotlib ipykernel
   ```
4. Open `gan.ipynb` and click **Run All** (about 1 hour with a GPU).

The data downloads to the `data/` folder the first time. It is large, so it is not in the repository.

## Team

| Name | Student ID |
|---|---|
| Sema Sert | ER2337 |
| Ceyda Çağ | ER2347 |
