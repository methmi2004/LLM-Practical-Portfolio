\# Lab Sheet 4 – Fine-Tuning an LLM Using LoRA/QLoRA



\## 1. Project Overview



This project demonstrates how to fine-tune a small, instruction-tuned Large Language Model (LLM) using \*\*LoRA (Low-Rank Adaptation)\*\* and \*\*QLoRA (Quantized Low-Rank Adaptation)\*\*.



The main purpose of this practical is to customize a pre-trained language model to answer questions related to a specific domain.



For this experiment, the selected domain is a \*\*Computer Shop Assistant\*\*. The model is trained using a small dataset containing 30 question-and-answer pairs about computer products, accessories, laptop repairs, software installation, and customer services.



The project uses the Qwen2.5-0.5B-Instruct model and Hugging Face libraries to perform parameter-efficient fine-tuning.



After training, the original model and fine-tuned model are tested using the same questions to observe differences in their responses.



\## 2. Project Objectives



The main objectives of this practical are:



\- Install the required libraries for LLM fine-tuning.

\- Check GPU availability and identify its type and memory.

\- Select a small instruction-tuned causal language model.

\- Create a domain-specific dataset containing at least 30 question-and-answer pairs.

\- Configure LoRA using the PEFT library.

\- Apply 4-bit quantization to reduce memory requirements.

\- Fine-tune the model using supervised fine-tuning with TRL's SFTTrainer.

\- Test the original and fine-tuned models using the same questions.

\- Evaluate the responses to questions that were not included in the training dataset.

\- Save the fine-tuned model for future use.



\## 3. Technologies and Libraries



The following technologies and libraries are used in this project.



| Technology / Library | Purpose |

|---|---|

| Python | Main programming language |

| Google Colab | Development and execution environment |

| PyTorch | Deep learning framework |

| Transformers | Loading and using the pre-trained language model |

| Hugging Face Datasets | Creating and managing the dataset |

| PEFT | Implementing parameter-efficient fine-tuning |

| TRL | Supervised fine-tuning using SFTTrainer |

| Accelerate | Managing model execution and hardware |

| BitsAndBytes | 4-bit model quantization |

| Qwen2.5-0.5B-Instruct | Selected pre-trained language model |



\## 4. Development Environment



The experiment is implemented using Google Colab.



A GPU is useful for LLM fine-tuning because it accelerates mathematical operations and tensor computations required during model training. It also reduces training time compared with CPU-based execution.



\### GPU Configuration



The GPU availability is checked using PyTorch.



The following code is used:



```python

import torch



print("GPU available:", torch.cuda.is\_available())



if torch.cuda.is\_available():

&#x20;   print("GPU name:", torch.cuda.get\_device\_name(0))

&#x20;   print(

&#x20;       "GPU memory:",

&#x20;       round(

&#x20;           torch.cuda.get\_device\_properties(0).total\_memory / 1024\*\*3,

&#x20;           2

&#x20;       ),

&#x20;       "GB"

&#x20;   )

else:

&#x20;   print("No GPU available")

```



\*\*Actual GPU information:\*\* Record the GPU name and memory displayed by your Google Colab environment.



\## 5. Installation of Required Libraries



The required libraries are installed using the following command:



```python

!pip install -q transformers datasets peft trl accelerate bitsandbytes

```



These libraries provide the tools needed for model loading, dataset preparation, quantization, fine-tuning, and model evaluation.



\## 6. Selected Pre-trained Language Model



The selected model is:



\*\*Qwen/Qwen2.5-0.5B-Instruct\*\*



Model link: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct



This is a relatively small instruction-tuned causal language model. It is selected because its size makes it suitable for experimentation with limited computing resources.



The tokenizer and model are loaded using the Hugging Face Transformers library.



\## 7. Dataset Preparation



A custom dataset containing \*\*30 question-and-answer pairs\*\* is created for the computer-shop domain.



The dataset focuses on common customer questions about:



\- Laptop and desktop computer sales.

\- Computer accessories.

\- Keyboards, mice, monitors, and printers.

\- Laptop repairs and screen replacement.

\- RAM and SSD upgrades.

\- Software installation.

\- Windows installation.

\- Virus removal.

\- Data recovery.

\- Product warranties and returns.

\- Computer recommendations.



Each example contains a question and its corresponding answer.



The dataset is converted into a Hugging Face Dataset format and then formatted using the model's chat template.



This allows the model to learn from user questions and expected assistant responses.



\## 8. Model Quantization Using QLoRA



To reduce GPU memory requirements, the model is loaded using 4-bit quantization.



The BitsAndBytes library is used with the NF4 quantization format.



The main benefits of quantization are:



\- Reducing model memory requirements.

\- Making model loading more efficient.

\- Supporting fine-tuning on limited GPU resources.

\- Reducing the computational requirements of experimentation.



QLoRA combines quantization with LoRA-based parameter-efficient fine-tuning.



\## 9. LoRA Configuration



LoRA is implemented using the PEFT library.



Instead of updating all the parameters of the original model, LoRA introduces additional trainable low-rank matrices into selected model layers.



The configuration used in this experiment includes:



| Parameter | Value |

|---|---|

| Rank (r) | 8 |

| LoRA Alpha | 16 |

| LoRA Dropout | 0.05 |

| Bias | none |

| Task Type | CAUSAL\_LM |

| Target Modules | q\_proj, k\_proj, v\_proj, o\_proj, gate\_proj, up\_proj, down\_proj |



LoRA reduces the number of trainable parameters and makes fine-tuning more memory-efficient.



\## 10. Supervised Fine-Tuning



The model is fine-tuned using the `SFTTrainer` provided by the Hugging Face TRL library.



The training configuration includes:



| Training Parameter | Value |

|---|---|

| Number of epochs | 3 |

| Batch size | 2 |

| Gradient accumulation steps | 4 |

| Learning rate | 0.0002 |

| Maximum sequence length | 512 |

| Logging steps | 5 |

| Optimizer precision flags | FP16 disabled, BF16 disabled |



The FP16 and BF16 training flags are disabled in this configuration to avoid the mixed-precision gradient-scaler error encountered during the experiment.



During training, the model learns to generate responses based on the computer-shop dataset.



Training loss and progress information are monitored to observe the training process.



\## 11. Model Evaluation



After fine-tuning, both the original model and fine-tuned model are tested.



Five test questions are used. These questions are not included in the original training dataset.



The test questions include:



1\. What computer would you recommend for a university student?

2\. I need a computer for video editing. What should I consider?

3\. My laptop is very slow. What can I do?

4\. Can you recommend accessories for online meetings?

5\. What should I check before buying a second-hand laptop?



The same questions are provided to both models to make the comparison consistent.



\### Evaluation Criteria



The responses are evaluated based on:



\- Relevance to the question.

\- Accuracy of the information.

\- Domain-specific knowledge.

\- Clarity of the response.

\- Helpfulness of the generated answer.

\- Ability to respond to unseen questions.



\## 12. Original Model vs Fine-Tuned Model



The original pre-trained model is loaded separately for comparison.



Both models receive the same test questions, and their generated responses are displayed.



The comparison helps identify whether fine-tuning improves the model's ability to respond to computer-shop-related questions.



\### Results



The following table can be completed using the actual outputs generated during testing.



| Test Question | Original Model | Fine-Tuned Model | Observation |

|---|---|---|---|

| Laptop recommendation for a university student | Generated response | Generated response | Compare relevance |

| Computer for video editing | Generated response | Generated response | Compare helpfulness |

| Slow laptop troubleshooting | Generated response | Generated response | Compare suggestions |

| Online meeting accessories | Generated response | Generated response | Compare domain knowledge |

| Second-hand laptop purchasing advice | Generated response | Generated response | Compare response quality |



The actual model responses should be added to the table after completing the experiment.



\## 13. Saving the Fine-Tuned Model



After successful training, the fine-tuned model and tokenizer are saved using:



```python

trainer.save\_model("./computer\_shop\_finetuned")



tokenizer.save\_pretrained("./computer\_shop\_finetuned")

```



The model can then be compressed into a ZIP file and downloaded from Google Colab to a local computer.



The saved PEFT model contains the LoRA adapter weights and configuration rather than necessarily containing the complete base model.



The original Qwen2.5-0.5B-Instruct model is still required when loading the adapter for inference.



\## 14. Project Structure



The recommended project structure is:



```text

LLM-LoRA-Fine-Tuning/

│

├── README.md

│

└── Note Books/

&#x20;   └──  Fine\_Tuning\_LLM\_LoRA.ipynb```



\### File Descriptions



\- `README.md` – Project documentation and instructions.

\- `Fine\_Tuning\_LLM\_LoRA.ipynb` – Google Colab notebook containing the complete implementation.



\## 15. Limitations



Although the experiment demonstrates domain-specific fine-tuning, it has some limitations:



\- The dataset contains only 30 examples, which is relatively small for training a language model.

\- The model may not generalize well to questions outside the training domain.

\- The generated responses may contain incorrect or incomplete information.

\- The model is not connected to a real computer-shop inventory or product database.

\- Fine-tuning does not guarantee that every generated response will be accurate.

\- The experiment is intended for educational purposes rather than production-level customer support.



\## 16. Conclusion



This practical demonstrates how a small instruction-tuned Large Language Model can be fine-tuned using LoRA and QLoRA techniques.



A computer-shop dataset containing 30 question-and-answer pairs was created and used to customize the Qwen2.5-0.5B-Instruct model.



The PEFT library was used to configure LoRA, while 4-bit quantization helped reduce memory requirements. The TRL library's SFTTrainer was used to perform supervised fine-tuning.



Finally, the original model and fine-tuned model were evaluated using the same unseen test questions.



This experiment provides practical experience with LLM fine-tuning, dataset preparation, quantization, parameter-efficient training, and model evaluation.



The final comparison helps demonstrate the potential benefits and limitations of adapting a pre-trained language model to a specific domain.





