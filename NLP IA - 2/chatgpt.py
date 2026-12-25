import spacy
nlp=spacy.load("en_core_web_sm")
text="""Elon Musk is the CEO of tesla.
He was born on June 28, 1971 in pretoria south africa """
doc=nlp(text)
print("Extracted named entities: ")
for ent in doc.ents:
  print(f"{ent.text:.20} -> {ent.label_}")
persons=[ent.text for ent in doc.ents if ent.label_=="PERSON"]
print("person found : ",persons)


from transformers import AutoModelForCausalLM,AutoTokenizer
import torch
MODEL="microsoft/DialoGPT-small"
tokenizer=AutoTokenizer.from_pretrained(MODEL)
model=AutoModelForCausalLM.from_pretrained(MODEL)
model.eval()
def chat_loop():
  print("DialoGPT chatbot -- type 'quit' to exit")
  chat_history_ids=None
  while true:
    use=input("You: ")
    if user.strip().lower() in ('quit','exit'):
      break
    new_input_ids=tokenixer.encode(user+tokenizer.eos_token,return_tensors='pt')
    if chat_history_ids is None:
      bot_input_ids=new_input_ids
    else:
      bot_input_ids=torch.cat([chat_history_ids,new_input_ids],dim=1)
    chat_history_ids=model.generate(
        bot_input_ids,
        max_length=bot_input_ids.shape[-1]+50,
        pad_token_id=tokenizer.eos_token_id,
        do_sample=True,
        tok_k=50,
        top_p=0.95,
        temperature=0.7,
    )
    reply_ids=chat_history_ids[:,not_input_ids.shape[-1]:]
    reply=tokenizer.decode(reply_ids[0],skip_special_tokens=True)
    print("Bot : ",reply)
if __name__=="__main__":
  chat_loop()
