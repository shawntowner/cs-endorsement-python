# Online Safety Scenario Quiz

An interactive multiple-choice quiz that helps high school students think through real online safety situations: cyberbullying in games, phishing texts, sharing images without consent, and being a positive digital citizen. Students pick a response to each situation and get instant feedback explaining the best choice.

## Who it is for

- **Students:** high school (grades 9–12). No prior online safety knowledge required.
- **Teachers:** any subject or advisory/homeroom setting. Commonly used in digital citizenship units, health or advisory periods, library/media classes, and computer science courses.
- **Adults running clubs or after-school programs** who want a low-prep discussion starter.
- No student accounts, sign-ins, or internet access during play are needed. The quiz is a single Python file that runs entirely on one computer or a classroom projector.

## How to run it

1. Make sure Python 3 is installed (it is preinstalled on Mac and most school laptops; on Windows, download it from [python.org](https://www.python.org/downloads/)). Check with:
   ```
   python3 --version
   ```
2. Download `scenario_quiz.py` from this repository (green **Code** button → **Download ZIP**, or click the file → **Raw** → save).
3. Open a terminal, navigate to where you saved it, and run:
   ```
   python3 scenario_quiz.py
   ```
4. The quiz starts immediately in the terminal window. Each scenario shows a situation and three numbered choices. Students answer by typing the number and pressing Enter. Feedback explains why the chosen answer is or is not the best one.
5. At the end, the quiz shows a score and a closing message. Run it as many times as you like, or have students take turns reading scenarios aloud while the class votes before the "player" types the answer.

## How to change it

Adding a scenario means appending one entry to the `scenarios` list inside `scenario_quiz.py`. Each entry follows this exact structure:

```python
{
    "situation": "A short, realistic description of a situation, written in second person.",
    "choices": [
        "A tempting but risky response.",
        "The safest, most constructive response.",
        "An extreme or unhelpful response.",
    ],
    "best": 2,  # the number of the best choice, counting from 1
    "why": "One or two sentences explaining what makes the best answer best. This is shown to students after they answer.",
}
```

Guidelines:

- Keep the situation short (one or two sentences) and age-appropriate for your students.
- Include exactly **three** choices; the quiz code expects that.
- Set `"best"` to the position (1, 2, or 3) of the correct choice. Vary its position between scenarios so students can't guess a pattern.
- The `"why"` field is the teaching moment: explain the consequence, not just "that's wrong."
- Save the file and run it again to confirm your scenario appears and the correct answer is marked.

## Classroom notes

- **Time needed:** about 10–15 minutes to run all scenarios with discussion, or 30–40 minutes if you pause after each one for a short class conversation. Prep time: under 5 minutes.
- **How to introduce it:** Explain that the quiz is not graded and there is no "gotcha": the goal is to practice deciding what to do before it happens in real life.
- **How to run the discussion:** After each answer, read the "why" aloud and ask one follow-up: "Has anything like this ever happened to someone you know?" Let volunteers share general stories, not names.
- **What to watch for:** Students who say the risky answers are "obviously wrong" may still choose them in private: treat every answer choice as a real behavior worth discussing, not just the correct one. Watch for a student who goes quiet during a scenario that hits close to home (cyberbullying or image sharing especially); follow up privately later and know your school's reporting procedure for disclosures. Avoid letting the class pile on the "bad" answer choice: redirect to what makes the good answer work.
