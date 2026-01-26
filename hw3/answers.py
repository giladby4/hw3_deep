r"""
Use this module to write your answers to the questions in the notebook.

Note: Inside the answer strings you can use Markdown format and also LaTeX
math (delimited with $$).
"""

# ==============
# Part 1 answers


def part1_rnn_hyperparams():
    hypers = dict(
        batch_size=0,
        seq_len=0,
        h_dim=0,
        n_layers=0,
        dropout=0,
        learn_rate=0.0,
        lr_sched_factor=0.0,
        lr_sched_patience=0,
    )
    # TODO: Set the hyperparameters to train the model.
    # ====== YOUR CODE: ======
    hypers = dict(
        batch_size=128,
        seq_len=128,
        h_dim=256,
        n_layers=2,
        dropout=0.3,
        learn_rate=0.001,
        lr_sched_factor=0.5,
        lr_sched_patience=3,
    )
    # ========================
    return hypers


def part1_generation_params():
    start_seq = ""
    temperature = 0.0001
    # TODO: Tweak the parameters to generate a literary masterpiece.
    # ====== YOUR CODE: ======
    start_seq = "YUVAL. To be or not to be"
    temperature = 1  
    # ========================
    return start_seq, temperature


part1_q1 = r"""
We split the corpus because training on the entire text would require impossible amounts of GPU memory to store the computational graph for gradients.
Additionally, breaking the text into batches allows the model to update its weights frequently, leading to faster and more efficient convergence.

"""

part1_q2 = r"""

Because during training, even though we cut the text into small sequences, we pass the hidden state from one sequences to the next so the model's "brain" never actually resets.
"""

part1_q3 = r"""
It is connected to the last answer: 
Since we pass the hidden state from one batch to the next to maintain 'memory', shuffling would provide the model with a sequence that doesn't make sense
"""

part1_q4 = r"""
1. We lower the temperature to make the model more focused: 
By concentrating the probability on the most likely next characters, we reduce "noise" and help the model stick to the patterns it learned during training.
2. When the tempreture is too high, the model become more random, giving 'weird' choise of characters similiar probability to apear as 'normal' ones.
3. When the temperature is too low, the model is stuck on very strict patterns and bacome deterministic, so it tend to get into loops.

"""
# ==============


# ==============
# Part 2 answers

PART2_CUSTOM_DATA_URL = None


def part2_vae_hyperparams():
    hypers = dict(
        batch_size=0, h_dim=0, z_dim=0, x_sigma2=0, learn_rate=0.0, betas=(0.0, 0.0),
    )
    # TODO: Tweak the hyperparameters to generate a former president.
    # ====== YOUR CODE: ======
    pass
    # ========================
    return hypers


part2_q1 = r"""
**Your answer:**
"""

part2_q2 = r"""
**Your answer:**
"""

part2_q3 = r"""
**Your answer:**
"""

part2_q4 = r"""
**Your answer:**
"""


def part3_transformer_encoder_hyperparams():
    hypers = dict(
        embed_dim = 0, 
        num_heads = 0,
        num_layers = 0,
        hidden_dim = 0,
        window_size = 0,
        droupout = 0.0,
        lr=0.0,
    )

    # TODO: Tweak the hyperparameters to train the transformer encoder.
    # ====== YOUR CODE: ======
    pass
    # ========================
    return hypers


part3_q1 = r"""
**Your answer:**
"""

part3_q2 = r"""
**Your answer:**
"""

# ==============
