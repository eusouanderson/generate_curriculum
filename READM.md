## Dependencias do Sistema

### Debian

```json

sudo apt install -y libcairo2 libpango-1.0-0 libpango1.0-dev \
                   libgdk-pixbuf-2.0-0 libgdk-pixbuf-2.0-dev \
                   libffi-dev libxml2 libxslt1.1 shared-mime-info
```

poetry run python main.py input.html output.pdf --backend weasyprint

No mesmo arquivo, adicione uma seção [tool.taskipy.tasks]:

[tool.taskipy.tasks]

# Tarefa para gerar PDF usando WeasyPrint

generate-pdf = "python main.py input.html output.pdf --backend weasyprint"
