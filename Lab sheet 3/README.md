\# PUSL 3205 – Lab Sheet 03

\# Developing a Tiny Transformer Language Model



\## 1. Introduction



This practical focuses on developing a small Transformer-based language model using PyTorch and the TinyStories dataset from Hugging Face.



The main purpose of this practical is to understand how a Transformer language model works, how text data is processed, how a model is trained to predict the next character, and how the trained model can generate new text.



The project uses a small character-level Transformer model to learn patterns from children's stories and generate new stories based on a given prompt.



\## 2. Objectives



\- Load and explore the TinyStories dataset.

\- Understand the structure and length of text data.

\- Perform character-level text preprocessing.

\- Convert text characters into numerical token IDs.

\- Prepare input and target sequences for training.

\- Build a small Transformer language model using PyTorch.

\- Train the model using training and validation data.

\- Monitor training and validation loss.

\- Evaluate the model using validation loss and perplexity.

\- Generate new text using the trained model.

\- Save the trained model checkpoint.



\## 3. Technologies and Libraries Used



| Technology / Library | Purpose |

|---|---|

| Python | Main programming language |

| Google Colab | Cloud-based development environment |

| PyTorch | Building and training the Transformer model |

| Hugging Face Datasets | Loading the TinyStories dataset |

| NumPy | Numerical calculations and data analysis |

| Matplotlib | Visualizing story lengths and training results |

| Math | Calculating model perplexity |



\## 4. Dataset



\*\*Dataset Name:\*\* TinyStories



\*\*Dataset Source:\*\* Hugging Face



\*\*Dataset ID:\*\* `roneneldan/TinyStories`



\*\*Dataset Link:\*\* https://huggingface.co/datasets/roneneldan/TinyStories



TinyStories is a dataset containing short, simple stories. It is suitable for experimenting with small language models and understanding how language models learn patterns from text.



For this practical, a smaller subset of the dataset was selected to reduce the computational requirements.



\### Dataset Selection



\- Training dataset: 1,000 stories.

\- Validation dataset: 200 stories.

\- Training data was loaded using streaming.

\- Validation data was also loaded using streaming.



\## 5. Implementation and Practical Tasks



\### Task 01 – Check the Environment and GPU Availability



The first step is to check the installed PyTorch version and identify whether a GPU is available.



The notebook checks:



\- PyTorch version.

\- GPU availability.

\- GPU device name.

\- Whether the system is using CPU or GPU.



\*\*Result:\*\*



\- PyTorch Version: 2.14.1+cu130

\- GPU Available: True

\- GPU: Tesla T4



A GPU is useful because it can accelerate the mathematical calculations required during neural network training.



\### Task 02 – Install and Import Required Libraries



The required libraries were installed and imported into the Google Colab environment.



Libraries used:



\- torch

\- torch.nn

\- torch.nn.functional

\- matplotlib

\- numpy

\- datasets

\- itertools

\- math

\- time

\- os



These libraries support dataset loading, numerical operations, Transformer development, training, evaluation, and visualization.



\### Task 03 – Load the TinyStories Dataset



The TinyStories dataset was loaded from Hugging Face using the `load\_dataset()` function.



The training split was loaded using streaming to avoid downloading the complete dataset.



Only the first 1,000 stories were selected for this practical.



\*\*Result:\*\*



Number of training stories: 1,000



\### Task 04 – Explore Sample Stories



Three sample stories were displayed to understand the structure and content of the dataset.



This step helps to identify:



\- How stories are written.

\- How sentences are structured.

\- How paragraphs are separated.

\- What type of vocabulary is used.



The selected stories contain simple sentences, characters, and everyday situations.



\### Task 05 – Analyze Story Lengths



The length of each story was calculated using Python.



The following statistical measurements were identified:



\- Shortest story.

\- Longest story.

\- Average story length.

\- Median story length.



A histogram was created using Matplotlib to visualize the distribution of story lengths.



\*\*Results:\*\*



| Measurement | Result |

|---|---:|

| Shortest story | 274 characters |

| Longest story | 4,123 characters |

| Average story length | 941.64 characters |

| Median story length | 814 characters |



The histogram helps to understand how story lengths are distributed within the selected dataset.



\### Task 06 – Perform Character-Level Tokenization



Character-level tokenization was used to convert text into numerical values.



First, all selected training stories were combined into one text sequence.



Then, unique characters were identified and assigned numerical IDs using two dictionaries:



\- `stoi`: Converts characters into numerical IDs.

\- `itos`: Converts numerical IDs back into characters.



An unknown token was also created to handle characters that were not included in the vocabulary.



\*\*Results:\*\*



\- Total characters: 943,638

\- Vocabulary size: 76



The numerical representation allows the Transformer model to process text data.



\### Task 07 – Prepare Validation Data



The validation split was loaded separately from the TinyStories dataset.



The first 200 validation stories were selected and converted into numerical representations using the same character vocabulary created from the training data.



Characters that were not found in the training vocabulary were assigned the unknown token ID.



\*\*Results:\*\*



\- Validation stories: 200

\- Validation characters: 155,594



Validation data is used to evaluate the model's performance on data that was not used for training.



\### Task 08 – Prepare Input and Target Sequences



Input and target sequences were created to train the language model to predict the next character.



The following parameters were used:



\- Block size: 128

\- Batch size: 32



The `get\_batch()` function randomly selects sequences from the encoded text.



The input sequence contains the original characters, while the target sequence contains the same characters shifted one position forward.



\*\*Results:\*\*



\- Input shape: (32, 128)

\- Target shape: (32, 128)



This process teaches the model to predict the next character based on the previous characters.



\### Task 09 – Build the Tiny Transformer Model



A custom Transformer language model was developed using PyTorch.



The model includes the following components:



1\. Token Embedding – Converts character IDs into numerical vectors.

2\. Position Embedding – Provides information about character positions.

3\. Transformer Encoder Layers – Learn relationships between characters.

4\. Causal Attention Mask – Prevents the model from accessing future characters.

5\. Layer Normalization – Helps stabilize the model.

6\. Linear Language Model Head – Produces predictions for the next character.



The model uses the following configuration:



| Parameter | Value |

|---|---:|

| Embedding dimension | 128 |

| Number of attention heads | 4 |

| Number of Transformer layers | 2 |

| Dropout | 0.1 |

| Block size | 128 |

| Vocabulary size | 76 |



The Transformer architecture learns relationships between characters and uses the learned information to predict the next character.



\### Task 10 – Initialize the Model and Optimizer



The Transformer model was initialized using the selected configuration.



The AdamW optimizer was used to update the model parameters during training.



\*\*Optimizer Configuration:\*\*



\- Optimizer: AdamW

\- Learning rate: 0.0003

\- Weight decay: 0.01



Gradient clipping was also included during training to help control large gradients.



\*\*Result:\*\*



Total trainable parameters: 432,716



The model was successfully initialized and configured to run using the available GPU.



\### Task 11 – Test the Model Before Training



Before starting the complete training process, a sample input batch was passed through the Transformer model.



The model generated logits and calculated the initial cross-entropy loss.



\*\*Results:\*\*



\- Logits shape: (32, 128, 76)

\- Initial loss: 4.3685



This step confirms that the model can process input sequences and calculate the prediction loss.



\### Task 12 – Train the Transformer Model



The model was trained using the selected training dataset.



The following training settings were used:



| Parameter | Value |

|---|---:|

| Maximum iterations | 500 |

| Evaluation interval | 100 |

| Batch size | 32 |

| Block size | 128 |

| Learning rate | 0.0003 |

| Optimizer | AdamW |



During training:



1\. Input and target batches were generated.

2\. The model predicted the next characters.

3\. Cross-entropy loss was calculated.

4\. Backpropagation was performed.

5\. Gradient clipping was applied.

6\. The optimizer updated the model parameters.

7\. Training and validation losses were evaluated.



\*\*Training Results:\*\*



| Training Step | Training Loss | Validation Loss |

|---|---:|---:|

| 0 | 4.0752 | 4.0727 |

| 100 | 2.4652 | 2.4600 |

| 200 | 2.2967 | 2.3059 |

| 300 | 2.1030 | 2.0975 |

| 400 | 1.9199 | 1.8895 |

| 499 | 1.7954 | 1.7613 |



Total training time: 5.5 seconds (as recorded in the notebook).



The results show that both training and validation loss decreased during training, indicating that the model learned patterns from the selected stories.



\### Task 13 – Visualize Training and Validation Loss



Matplotlib was used to visualize the training and validation loss values.



A line graph was created using:



\- Training steps.

\- Training loss.

\- Validation loss.



The graph displays how the model's loss changes during the training process.



The loss curve was also saved as:



`loss\_curve.png`



The decreasing loss values indicate that the model improved its next-character prediction performance during training.



\### Task 14 – Evaluate the Model Using Perplexity



The final training and validation losses were calculated after completing the training process.



Perplexity was calculated using the exponential of the validation loss.



Formula:



`Perplexity = exp(Validation Loss)`



\*\*Final Results:\*\*



| Evaluation Metric | Result |

|---|---:|

| Final Training Loss | 1.7988 |

| Final Validation Loss | 1.7609 |

| Validation Perplexity | 5.8177 |



A lower perplexity generally indicates that the language model is more confident in its predictions.



These results provide an indication of how well the model learned the character patterns from the dataset.



\### Task 15 – Generate New Text



After training, the model was used to generate a new story.



The `generate\_text()` function was created to generate characters one at a time using the model's predictions.



The following settings were used:



\- Prompt: `Once upon a time`

\- Maximum new tokens: 300

\- Temperature: 0.8



The model uses softmax probabilities and random sampling to select the next character.



\*\*Generated Output:\*\*



The model generated text beginning with the selected prompt:



`Once upon a time and excite th rack ind it had...`



The generated output demonstrates that the trained model can produce new text. However, the generated story contains spelling and sentence-structure errors because the model is small and was trained for only 500 iterations.



\### Task 16 – Save the Trained Model



The trained Transformer model was saved as a checkpoint using PyTorch.



The checkpoint contains:



\- Model state dictionary.

\- Model configuration.

\- Character-to-ID dictionary (`stoi`).

\- ID-to-character dictionary (`itos`).



The model was saved using the filename:



`tiny\_transformer\_checkpoint.pth`



The checkpoint was successfully created.



Finally, the Google Colab file download function was used to download the saved model checkpoint.



\## 6. Results and Discussion



The practical successfully demonstrated the development and training of a small character-level Transformer language model using PyTorch.



The TinyStories dataset was used to train the model with 1,000 training stories and 200 validation stories.



The model contained 432,716 trainable parameters and was trained for 500 iterations using a Tesla T4 GPU.



The training loss decreased from 4.0752 at step 0 to 1.7954 at step 499. The validation loss also decreased from 4.0727 to 1.7613.



The final validation perplexity was approximately 5.82.



The model was able to generate new text using the prompt "Once upon a time". However, the generated text was not completely readable or grammatically correct.



This is expected because the model has a relatively small architecture, uses character-level tokenization, and was trained on a limited subset of the dataset.



Overall, the practical demonstrates the basic workflow of developing, training, evaluating, and using a Transformer-based language model.



\## 7. Conclusion



This practical provided hands-on experience in developing a Tiny Transformer language model using Python and PyTorch.



The practical covered dataset loading, text exploration, character-level tokenization, sequence preparation, Transformer architecture development, model training, loss visualization, evaluation, text generation, and model saving.



The results show that the model successfully learned character patterns from the TinyStories dataset and generated new text based on a given prompt.



Although the generated stories were not completely accurate, the practical helped demonstrate the fundamental concepts behind Transformer-based language models and next-character prediction.



\## 8. Project Structure



```text

PUSL3205\_Lab03/

│

├── notebooks/

│   └── Tiny\_Transformer\_Language\_Model.ipynb

│

├── outputs/

│   └── loss\_curve.png

│

├── models/

│   └── tiny\_transformer\_checkpoint.pth

│

└── README.md

```



\*Note: The structure above is a suggested organization for the project repository. Place the notebook, loss graph, and model checkpoint in the corresponding folders when organizing the GitHub repository.\*



\## 9. How to Run the Project



1\. Clone or download the project repository.

2\. Open Google Colab.

3\. Upload the Jupyter Notebook.

4\. Select a GPU runtime if available.

5\. Run the notebook cells in sequential order.

6\. Allow the dataset to load from Hugging Face.

7\. Execute the preprocessing and model-building steps.

8\. Train the Transformer model.

9\. Review the training and validation loss graph.

10\. Evaluate the model using validation loss and perplexity.

11\. Generate new text using the trained model.

12\. Save and download the model checkpoint.



\## 10. References



1\. Hugging Face – TinyStories Dataset: https://huggingface.co/datasets/roneneldan/TinyStories

2\. PyTorch Documentation: https://pytorch.org/docs/stable/index.html

3\. Hugging Face Datasets Documentation: https://huggingface.co/docs/datasets

4\. Matplotlib Documentation: https://matplotlib.org/stable/index.html



\---



\*\*Module:\*\* PUSL 3205 – Large Language Models and Generative AI



\*\*Practical:\*\* Lab Sheet 03 – Developing a Tiny Transformer Language Model



\*\*Programming Language:\*\* Python



\*\*Development Environment:\*\* Google Colab

