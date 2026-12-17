# Agendix

**Plataforma SaaS de Agendamento e Gestão de Serviços**

O Agendix é uma aplicação web desenvolvida para facilitar o gerenciamento de negócios que trabalham com agendamentos de serviços. A proposta é oferecer uma plataforma centralizada, organizada e intuitiva, permitindo que diferentes empresas gerenciem suas operações em um único ambiente.

O projeto está sendo desenvolvido com foco em escalabilidade, organização de código e isolamento de dados entre empresas.

## Objetivo do Projeto

Desenvolver uma solução SaaS que permita a diferentes estabelecimentos administrar seus negócios, organizar serviços e otimizar o processo de gerenciamento de agendamentos.

## Funcionalidades

- Cadastro e gerenciamento de empresas.
- Gerenciamento de categorias de serviços.
- Organização e gerenciamento de serviços.
- Autenticação e gerenciamento de usuários.
- Separação de dados por empresa.
- Interface administrativa para gerenciamento das informações.

*Projeto em desenvolvimento: novas funcionalidades serão adicionadas gradualmente.*

## Tecnologias Utilizadas

- **Python** – Linguagem de programação.
- **Django** – Framework web backend.
- **SQLite** – Banco de dados utilizado no ambiente de desenvolvimento.
- **HTML5** – Estrutura das páginas.
- **CSS3** – Estilização das interfaces.
- **Bootstrap** – Componentes e responsividade.
- **Git e GitHub** – Versionamento e gerenciamento do código.

## Estrutura do Projeto

```text
Agendix/
├── config/
├── business/
├── category/
├── services/
├── templates/
├── static/
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/edilsonsalustiano/Agendix.git
```

### 2. Entrar na pasta

```bash
cd Agendix
```

### 3. Criar ambiente virtual

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Executar as migrações

```bash
python manage.py migrate
```

### 7. Criar superusuário

```bash
python manage.py createsuperuser
```

### 8. Iniciar o servidor

```bash
python manage.py runserver
```

Acesse no navegador:

http://127.0.0.1:8000/

## Desenvolvimento

O Agendix está em desenvolvimento contínuo, com foco na construção de uma arquitetura organizada, manutenção facilitada e evolução das funcionalidades.

## Autor

**Edilson Salustiano**

Desenvolvedor Backend | Python | Django

- GitHub: https://github.com/edilsonsalustiano

---

*Agendix — Simplificando a gestão, otimizando o tempo.*
