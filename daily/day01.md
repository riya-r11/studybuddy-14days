# Day 1 Learnings

- An **AI agent** is software that perceives information, reasons about a goal, uses tools, and takes actions—often across multiple steps—with limited human supervision. Unlike a basic chatbot, it can do more than generate text: it can plan work, call APIs, retrieve information, update systems, and adapt based on results.

- A **chatbot** mainly responds to questions or follows predefined flows; an **AI agent** pursues a goal, plans multiple steps, uses tools, and takes actions autonomously.

- **LLM** : A large language model is a neural network trained on massive amounts of text data to predict the next token in a sequence. Through this simple training objective — given all the previous tokens, what comes next? — the model learns language structure and world knowledge. Models are trained in the following way: 
1. *Pre-training* : Models learn from massive text corpora – books, articles, websites, code repositories – to predict the next token in sequences.
2. *Supervised Fine-Tuning (SFT)* on curated examples of desired behavior – question-answer pairs, instruction-following examples, and task demonstrations. This shapes the model's output style and teaches it to follow instructions reliably.
3. *RLHF and Preference learning* : Reinforcement Learning from Human Feedback has become standard for aligning models with human preferences. Human annotators compare model outputs, ranking responses by quality, helpfulness, and safety.

- A **token** is a unit of text which may represent a word, part of a word, punctuation, whitespace or other characters.
A **context window** is the maximum number of tokens an LLM can consider at once—essentially its “working memory,” such as 8K, 32K, or even 1M tokens depending on the model. 
Why Context Windows matter : Larger windows allow models to handle longer conversations, documents, and codebases. They reduce forgetting, improve coherence, and lower hallucinations.

- **LLMs are bad at**:
Hallucination and reliability (making up information)
Bias and fairness
Reasoning limitations
Prompt hacking
Limited Long term memory
Limited knowlege


- **Hallucination** Prompts:
"Which of the following celebrities is known for having a beard? Will Smith, Chris Pratt, Kevin Hart."
It returned a name as the answer, instead of - all of the above. so, failed to answer - all of the above.





- 
