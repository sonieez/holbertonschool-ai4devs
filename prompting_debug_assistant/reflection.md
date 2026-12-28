# Reflection on AI-Assisted Debugging

## Introduction
In this project I worked with five buggy snippets written in Python, JavaScript and C. They covered an off-by-one error, a logical error, a runtime exception, a syntax error and a misuse of data types. I used an AI assistant (Claude) to prepare the snippets and suggest fixes. The goal was to understand how useful AI can be in debugging and where its limits are.

## AI Strengths
The easiest bugs for the AI were the syntax error in bug4.js and the integer division in bug5.c. Both follow well-known patterns. The fixes were small and clear:

    - if (num % 2 === 0 {
    + if (num % 2 === 0) {

    - average = sum / 4;
    + average = sum / 4.0;

The AI also explained errors in simple language. When my terminal showed an UnboundLocalError, it pointed out that the variable `total` had not been created before the loop used it.

## AI Weaknesses
The hardest bugs to judge were the logical error in bug2.js and the empty category case in bug3.py. A logical error produces no error message, so the correct result depends on knowing the intention of the code. In bug3.py, returning 0 is a design choice; raising a clear exception could also be valid. There is also an important limitation in my test: the same AI wrote the bugs and fixed them, so it already knew the answers. This does not show how well it would perform on unfamiliar code.

## Human Role
Human work was still necessary. I had to create the files, set permissions, run the code and read the output. While typing bug1.py, I wrote periods instead of commas in a list, which caused an unplanned SyntaxError. The next run revealed the UnboundLocalError. These problems appeared only because the code was actually executed. A developer also has to decide what the program is supposed to do.

## Conclusion
I would give the AI's suggestions a fairly high level of trust for simple, isolated bugs, but not blind trust. Each fix should be tested with known inputs and expected outputs. In real projects, bugs often involve several files, missing context or unclear requirements, so AI may be less reliable there. Overall, AI made this process faster, especially when reading error messages. However, if I only copy its answers, I learn less. A better workflow is to read the error myself, form a guess, ask the AI for an explanation and then verify the fix. In this way, AI works as a helpful assistant, while responsibility for the final code stays with the developer.
