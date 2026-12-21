# Wordle
<p align="center">
  <img src="screenshot.png"
       alt="Poftioa website preview"
       width="800">
</p>
A small five-letter word guessing game made with Python and Pygame. It runs on desktop and can be built for the browser with pygbag.

## Play locally

Use Python 3.10 or newer. From this folder, install the dependencies and start the game:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

On Windows, activate the environment with:

```powershell
.venv\Scripts\activate
```

## Controls

- Type letters with your keyboard, or click the on-screen keys.
- Press **Enter** to submit a guess.
- Press **Backspace** to remove a letter.
- Click **New Game** to start with another word.
- After a round ends, press **Enter** to play again.

Green means the letter is in the right place. Yellow means it belongs somewhere else in the word. Gray means it is not used in the answer.

## Run in a browser

Install pygbag if you have not already:

```bash
python -m pip install --upgrade pygbag
```

Build and start the local browser test server:

```bash
python -m pygbag .
```

Open the local address shown in the terminal. The first browser launch can take a little longer while pygbag downloads its runtime.

## Publish with GitHub Pages

1. Create a GitHub repository and push this project to its `main` branch.
2. Open **Settings → Actions → General**. Under **Workflow permissions**, allow read and write access to the repository.
3. Push the project. The workflow in `.github/workflows/pygbag.yml` builds the game and publishes `build/web` to the `gh-pages` branch.
4. Open **Settings → Pages** and choose **Deploy from a branch**. Select `gh-pages` and the root folder.
5. Wait for the Pages deployment to finish. Your game will be available at `https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/`.

You can also run the workflow manually from the **Actions** tab.

## Run the tests

```bash
python -m unittest discover -s tests
```

## Project files

```text
wordle-voyage/
├── .github/workflows/pygbag.yml
├── tests/test_wordle.py
├── main.py
├── wordle.py
├── words.py
├── requirements.txt
└── README.md
```

The word bank is kept in `words.py`. Add five-letter words to `ANSWER_WORDS` to make them possible answers, or to `EXTRA_GUESSES` to allow them as guesses only.
