import sys
import app

def test():
    try:
        with open('uploads/Finance.txt', 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print("File read error:", e)
        return
        
    try:
        print("Preprocessing...")
        Spacy_tokens = app.pre_process(content, 1)
        print("Getting embeddings...")
        doc_embedding = app.get_doc_embeddings(Spacy_tokens, app.embd_model)
        doc_embedding = doc_embedding.reshape(1, -1)
        
        print("Predicting...")
        prediction = app.clf.predict(doc_embedding)[0]
        predict_proba = app.clf.predict_proba(doc_embedding)
        
        print("Analysis...")
        analysis = app.document_analysis_pipeline(content)
        print("Success:", prediction)
    except Exception as e:
        import traceback
        traceback.print_exc()

test()
