FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install streamlit torch torchvision timm pillow

CMD streamlit run app.py --server.port $PORT --server.address 0.0.0.0
