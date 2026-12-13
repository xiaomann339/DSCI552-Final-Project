# DSCI 552 Final Project: Transfer Learning for Image Classification

**Author:** Xiaoman Niu (GitHub: xiaomann339)

Seven-class scene classification (buildings, desert, forest, glacier, mountain, sea, street) using
pre-trained **ResNet50, ResNet101, EfficientNetB0 and VGG16** as frozen feature extractors.
All code, outputs, figures and the written conclusion are in the executed notebook.

## Repository structure

| Path | Contents |
|---|---|
| `notebook/final_project.ipynb` | Executed notebook (code, outputs, figures, conclusion) |
| `data/seg_train/`, `data/seg_test/` | Training and test images, one folder per class |
| `results/*_history.json`, `results/*_log.csv` | Per-epoch training/validation loss and accuracy of each model |
| `results/metrics.csv` | Precision, recall, F1 and AUC on train / validation / test |
| `results/training_curves.png`, `results/confusion_matrices.png` | Figures shown in the notebook |
| `results/test_probs.npz` | Predicted test-set class probabilities of each model |
| `requirements.txt` | Exact package versions used |

## Test-set results (macro-averaged)

| Model | Accuracy | Precision | Recall | F1 | AUC |
|---|---|---|---|---|---|
| ResNet101 | 0.9074 | 0.9115 | 0.9095 | 0.9094 | 0.9928 |
| ResNet50 | 0.9074 | 0.9138 | 0.9085 | 0.9093 | 0.9941 |
| EfficientNetB0 | 0.9000 | 0.9088 | 0.8984 | 0.9014 | 0.9922 |
| VGG16 | 0.8835 | 0.8888 | 0.8835 | 0.8848 | 0.9895 |

ResNet50, ResNet101 and EfficientNetB0 are statistically indistinguishable (McNemar test);
VGG16 is significantly worse. See the Conclusion section of the notebook for the full discussion.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# (or: pip install keras torch scikit-learn pandas matplotlib pillow jupyter)
jupyter notebook notebook/final_project.ipynb
```

- The notebook uses relative paths (`../data`, `../results`), so it must stay inside `notebook/`.
- Keras 3 runs on the PyTorch backend (set in the first cell). The original run used an Apple-silicon GPU (MPS);
  the code also runs on CPU or CUDA.
- Trained weights are not included (ResNet101's weights exceed GitHub's 100 MB file limit).
  Running the notebook from top to bottom therefore retrains all four models (about 4 hours on an
  Apple M-series GPU). All results of the original run are already saved in the notebook outputs and in `results/`.
