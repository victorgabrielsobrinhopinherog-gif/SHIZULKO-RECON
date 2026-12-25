⚡ SHIZULKO-RECON

SHIZULKO // ZERO DAY RESEARCH
INDEPENDENT SECURITY RESEARCH
Reconhecimento de baixa intrusão · OSINT · Python · Segurança cibernética
� � �
THINK LIKE AN ATTACKER. ANALYZE LIKE A RESEARCHER. DEFEND LIKE A PROFESSIONAL.

01 // Sobre o projeto
SHIZULKO-RECON é uma ferramenta de linha de comando desenvolvida em Python para coletar e organizar informações técnicas básicas de um domínio autorizado.
A versão atual consulta a resolução DNS, estabelece uma conexão TLS para obter metadados do certificado HTTPS e envia uma requisição HTTP HEAD para consultar metadados da resposta. Os resultados são exibidos no terminal e salvos em um relatório JSON.
O projeto integra o laboratório independente SHIZULKO e tem foco em aprendizado, desenvolvimento de ferramentas e documentação técnica.
Nota técnica: embora a ferramenta não explore vulnerabilidades nem tente autenticação, ela realiza conexões de rede com o domínio informado. Por isso, este projeto é descrito como reconhecimento de baixa intrusão, e não como reconhecimento estritamente passivo.
02 // Funcionalidades da versão 1.0.0
Recurso
O que faz
Resolução DNS
Obtém endereços associados ao domínio usando a resolução do sistema.
Certificado HTTPS
Consulta metadados do certificado apresentado pelo servidor.
TLS
Registra a versão TLS negociada na conexão.
HTTP HEAD
Consulta o status e alguns cabeçalhos da resposta HTTPS.
Relatório JSON
Salva domínio, horário UTC e resultados em arquivo JSON.
A ferramenta não realiza exploração de vulnerabilidades, varredura de portas, força bruta ou testes de autenticação.
03 // Tecnologias
O projeto utiliza módulos da biblioteca padrão do Python:
argparse — argumentos da linha de comando.
json — serialização dos resultados.
pathlib — criação e organização de arquivos.
socket — resolução DNS e conexão de rede.
ssl — conexão TLS e leitura de metadados do certificado.
urllib.request — requisição HTTP.
Dependências externas: nenhuma na versão atual.
04 // Requisitos
Python 3.
Conexão com a internet.
Linux, macOS ou Android com Termux.
05 // Instalação
Linux / macOS
Clone o repositório e entre na pasta:
git clone https://github.com/victorgabrielsobrinhopinherog-gif/SHIZULKO-RECON.git
cd SHIZULKO-RECON
Confira as opções:
python3 shizulko_recon.py --help
Android / Termux
Instale Python e Git:
pkg update
pkg install python git
Clone o repositório:
git clone https://github.com/victorgabrielsobrinhopinherog-gif/SHIZULKO-RECON.git
cd SHIZULKO-RECON
Confira as opções:
python shizulko_recon.py --help
06 // Utilização
A sintaxe geral é:
python3 shizulko_recon.py DOMINIO_AUTORIZADO
Para escolher a pasta de saída:
python3 shizulko_recon.py DOMINIO_AUTORIZADO --output reports
No Termux, use python no lugar de python3, caso esse seja o comando disponível no ambiente.
Execute a ferramenta somente em domínios próprios ou para os quais você tenha autorização explícita. Consulte --help para ver os argumentos aceitos pela versão instalada.
07 // Relatórios
Por padrão, os relatórios são gravados na pasta reports/. O nome do arquivo é derivado do domínio consultado.
Estrutura esperada:
SHIZULKO-RECON/
├── shizulko_recon.py
├── README.md
├── LICENCA
└── reports/
    └── dominio_autorizado_report.json
O JSON registra:
nome e versão da ferramenta;
domínio consultado;
data e horário em UTC;
resultados da resolução DNS;
metadados TLS/certificado;
metadados da resposta HTTP.
Os campos podem conter uma mensagem de erro quando uma consulta não puder ser concluída.
08 // Pesquisa e desenvolvimento
O laboratório SHIZULKO documenta estudos e projetos relacionados a:
fundamentos de redes e protocolos;
segurança de aplicações e APIs;
Linux e ambientes de desenvolvimento;
OSINT responsável;
programação Python;
documentação e análise técnica;
pesquisa em ambientes de teste autorizados.
Esses tópicos representam áreas de estudo e desenvolvimento, não alegações de certificações, descobertas ou experiência profissional.
09 // Roadmap
[x]
Publicação inicial do código.
[x]
Resolução DNS.
[x]
Consulta de metadados TLS/HTTPS.
[x]
Consulta de metadados HTTP.
[x]
Exportação de relatório JSON.
[ ]
Testes automatizados.
[ ]
Melhorias no tratamento de erros.
[ ]
Relatórios HTML.
[ ]
Aprimoramentos de usabilidade e documentação.
Itens não marcados são objetivos futuros, não recursos disponíveis na versão atual.
10 // Uso responsável
Este projeto destina-se a fins educacionais e a pesquisas de segurança autorizadas.
Analise somente sistemas próprios ou sistemas para os quais tenha permissão explícita.
Respeite o escopo, as regras e os limites definidos pelo responsável pelo sistema.
Não use os resultados para acessar dados privados ou prejudicar terceiros.
Interrompa a análise caso não tenha certeza de que a atividade está autorizada.
O autor não incentiva o uso da ferramenta para atividades ilegais ou acesso não autorizado.
11 // English
SHIZULKO-RECON is a Python command-line tool for collecting and organizing basic technical information about an authorized domain.
The current version performs DNS resolution, establishes a TLS connection to inspect certificate metadata, sends an HTTP HEAD request, and saves the results as a JSON report.
Current features
DNS resolution.
HTTPS certificate metadata.
Negotiated TLS version.
Basic HTTP response metadata.
JSON report generation.
Requirements
Python 3.
Internet connectivity.
Linux, macOS, or Android with Termux.
No third-party Python packages are required by the current version.
Responsible use
Only use this tool on systems you own or have explicit permission to assess. The tool makes network connections to the specified domain; it should not be described as strictly passive.

SHIZULKO // ZERO DAY RESEARCH
FIND. ANALYZE. UNDERSTAND. PROTECT.
Independent Security Research
