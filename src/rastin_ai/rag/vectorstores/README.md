به زبان ساده، پوشه‌ی `rag` مغزِ بخش جست‌وجو و پاسخ‌گویی به اسناد است.

کارش این است که فایل را به اطلاعات قابل جست‌وجو تبدیل کند و بعد هنگام سؤال کاربر، اطلاعات مرتبط را پیدا کند تا مدل بتواند جواب بدهد.

**شش مرحله اصلی دارد:**

1. **Extraction:** استخراج متن از PDF، Excel و فرمت‌های دیگر.
2. **Chunking:** تقسیم متن به قسمت‌های کوچک‌تر.
3. **Embedding:** تبدیل هر قسمت به اعداد (Vector).
4. **Indexing:** ذخیره Vectorها در Qdrant.
5. **Retrieval:** پیدا کردن قسمت‌های مرتبط با سؤال کاربر.
6. **Context Building:** آماده‌کردن اطلاعات پیدا‌شده برای ارسال به LLM.

بعد LLM با استفاده از این اطلاعات پاسخ را تولید می‌کند.

### **هر بخش چه کاری می‌کند؟**

| پوشه           | وظیفه ساده                  |
| -------------- | --------------------------- |
| `extraction`   | خواندن متن فایل             |
| `chunking`     | تقسیم متن                   |
| `embeddings`   | تبدیل متن به Vector         |
| `vectorstores` | ذخیره و جست‌وجوی Vectorها    |
| `retrieval`    | پیدا کردن اطلاعات مرتبط      |
| `context`      | آماده‌سازی اطلاعات برای LLM   |

**یک نکته مهم درباره معماری فعلی Rastin AI:**

- `RAG` مسئول پردازش و جست‌وجوی اطلاعات است.
- `document_ingestion.py` در `services` مراحل آماده‌سازی و ورود سند را هماهنگ می‌کند.
- `skills` ابزارهای خواندن فرمت‌های مختلف فایل را فراهم می‌کند.

یعنی این سه بخش با هم کار می‌کنند، اما مسئولیت‌های متفاوتی دارند.


### RAG Pipeline

Rastin AI uses a Retrieval-Augmented Generation (RAG) pipeline to retrieve relevant information from uploaded documents and generate context-aware answers.

**Pipeline:**

`Extraction → Chunking → Embedding → Indexing → Retrieval → Context Building → Generation`

| Component | Method / Technology |
|---|---|
| Chunking | Recursive Text Chunking |
| Chunk Size | 800 words |
| Chunk Overlap | 100 words |
| Embedding Model | OpenAI `text-embedding-3-small` |
| Vector Dimensions | 1536 |
| Vector Database | Qdrant |
| Search Strategy | Semantic Search |
| Similarity Metric | Cosine Similarity |
| Retrieval | Top-5 results |
| Generation Model | OpenAI `gpt-4o-mini` |

**Search Strategy:** The primary retrieval method is semantic vector search. A separate lexical matching mechanism exists for message attachments, but lexical and semantic scores are not combined. Therefore, the current implementation does not use hybrid search.

**Context Building:** Retrieved chunks are combined with source metadata to provide relevant context to the LLM for answer generation.