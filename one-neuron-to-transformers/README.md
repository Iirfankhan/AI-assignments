# One Neuron to Transformers

<<<<<<< HEAD
Deep learning basics assignment for my AI course. The notebook `one-neuron-to-transformers.ipynb` has five small tasks that go from a single neuron to a pretrained transformer, all written in PyTorch. The assignment sheet is in `Assignment_Deep_Learning_Basics.pdf`.

The settings (learning rates, epochs, layer sizes) are exactly as the assignment sheet gives them. The extra examples and test sentences lean towards football, mostly FC Barcelona and La Liga.

## Task 1: Your first neural network

Predicts a shop's delivery charge from the distance, using six data points.

- Model: one neuron, `nn.Linear(1, 1)`
- Training: SGD, learning rate 0.01, 2,000 epochs, MSE loss
- Prints `w` and `b` and predicts the charge for 10 km

Result: w = 3.000, b = 2.000, so the hidden rule is charge = 3 × km + 2 (in units of Rs 10). A 10 km delivery costs **Rs 320**.

## Task 2: A two-layer network with ReLU (electricity bill)

Learns a two-slope tariff: Rs 10 per unit up to 100 units, Rs 25 per unit above that. The network is never told the rule.

- Model: `Linear(1, 16)` → `ReLU` → `Linear(16, 1)`
- Training: Adam, learning rate 0.01, 3,000 epochs, with units ÷ 100 and bills ÷ 1,000
- Predicts the bill for 175 units, plots the learned line over the data, and finds where the line bends

Result: 175 units gives **Rs 2,875**, which matches the tariff exactly. The line bends at about **100 units**, where the slope changes from roughly Rs 10 to Rs 25 per unit.

## Task 3: A classifier, will a student pass?

Takes hours studied and hours slept for 12 students and predicts pass or fail.

- Model: `Linear(2, 8)` → `ReLU` → `Linear(8, 1)`
- Training: `BCEWithLogitsLoss`, Adam, learning rate 0.05, 1,000 epochs, inputs ÷ 10
- Reports accuracy and uses `torch.sigmoid` to give the chance of passing for two new students

Result: 100% accuracy on the table (12 out of 12). Studied 5 h and slept 7 h gives about 100% chance of passing; studied 2 h and slept 5 h gives about 0%. With only 12 rows the network pretty much memorised the data, so this accuracy isn't a fair test on new students.

## Task 4: Embeddings, a smart FAQ search

Turns each sentence into a vector of 384 numbers with `sentence-transformers/all-MiniLM-L6-v2` and picks the FAQ with the highest cosine similarity.

- `embed(text)` returns the 384-number vector for a sentence
- `most_similar(question, faqs)` returns the closest FAQ and its similarity score
- Tested on the three customer questions from the sheet: "How late are you open tonight?", "Can you bring the biryani to my house?" and "Do you take Visa?"
- Bonus: the same search on a football-club FAQ (tickets, megastore hours, stadium parking, refunds)

## Task 5: A review checker with a pretrained transformer

Uses `distilbert-base-uncased-finetuned-sst-2-english` with no training.

- `check_review(text)` returns `POSITIVE`, `NEGATIVE`, or `UNSURE` when the confidence is below 0.90
- Runs on eight football match reviews and counts how many land in each group
- Prints any review where the model disagrees with my own label and explains why. The example is a sarcastic review where the model reads the positive-sounding words instead of the tone.

## Answer sheet

The last cell of the notebook prints every answer for the assignment sheet in one place: `w` and `b`, the 10 km charge, the 175-unit bill, where the line bends, the accuracy and pass chances, the FAQ matches, and the review counts.
=======
Deep learning basics assignment for my AI course. Five small tasks that start with a single neuron and end with a pretrained transformer. Everything is in one Google Colab notebook.

Notebook: `Assignment_Deep_Learning_Basics.ipynb`

<!-- after you upload, put your repo link in the badge below -->
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR-USERNAME/AI-Assignments/blob/main/01-one-neuron-to-transformers/Assignment_Deep_Learning_Basics.ipynb)

## What's inside

| # | Task | What I built |
|---|------|--------------|
| 1 | Delivery charge | One neuron (`nn.Linear(1, 1)`) trained with SGD. It finds the hidden rule from six data points. |
| 2 | Electricity bill | `Linear(1, 16) → ReLU → Linear(16, 1)` trained with Adam. It learns a two-slope tariff, so the line bends. |
| 3 | Will a student pass? | A small classifier with two inputs, trained with `BCEWithLogitsLoss`. Outputs a pass probability using `torch.sigmoid`. |
| 4 | Smart FAQ search | Sentence embeddings (`all-MiniLM-L6-v2`) plus cosine similarity to match a customer question to the closest FAQ. |
| 5 | Review checker | A pretrained DistilBERT sentiment model wrapped in `check_review()`. It returns POSITIVE, NEGATIVE, or UNSURE when confidence is under 0.90. |

I kept the settings from the assignment sheet exactly as given (learning rates, epochs, layer sizes). The extra examples and test sentences lean towards football, mostly FC Barcelona and La Liga.

## Results (Tasks 1-3)

| Task | Result |
|------|--------|
| 1 | w = 3.000, b = 2.000, so the charge for 10 km is Rs 320 |
| 2 | 175 units gives Rs 2,875, and the line bends at about 100 units |
| 3 | 100% accuracy on the table. 5 h studied / 7 h slept is about 100% to pass, and 2 h / 5 h is about 0% |

Task 3 is only 12 rows, so the network pretty much memorised it. The accuracy there is not a fair test on new students.

Tasks 4 and 5 download models from Hugging Face, so their outputs appear when you run the notebook in Colab. The last cell prints every answer in one place.

## How to run

1. Click the Colab badge above, or upload the notebook to [colab.research.google.com](https://colab.research.google.com).
2. Run all cells (Runtime → Run all). A GPU is not needed.
3. Tasks 4 and 5 install `sentence-transformers` and `transformers` in their first cells, so the first run takes a minute or two.

Libraries: PyTorch, NumPy, Matplotlib, sentence-transformers, Hugging Face transformers.

## What I learned

- A single neuron is just a line, and gradient descent finds its weights.
- ReLU is what lets a network bend, and each hidden unit acts like a hinge.
- Scaling inputs (dividing by 100 or 1,000) makes Adam train much more smoothly.
- Embeddings match meaning, not exact words, so "Do you take Visa?" finds "Can I pay by card?".
- The pretrained sentiment model struggles with sarcasm, which is why the UNSURE threshold is useful.

## Folder layout

```
AI-Assignments/
└── 01-one-neuron-to-transformers/
    ├── Assignment_Deep_Learning_Basics.ipynb
    └── README.md
```
>>>>>>> d37ba997b59c615396fd2f7989923b7ff7d7b78f
=======
# AI-assignments
>>>>>>> 6ffd60977c4d265e1d3a0d253a14269c4d2bee98
