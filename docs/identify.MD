# SGA – Identificação por espécie (pesquisa e plano)
 
Pesquisa feita em 19/12/2026. Este documento é o ponto de partida para a próxima etapa:
**a tela "Cadastrar Animal" deixa de mostrar o formulário direto e passa a pedir primeiro a espécie.**
Cada espécie terá os campos de identificação corretos.
 
> Status: **implementado em 20/12/2026** (veja a seção 6). As seções 1 a 4 guardam a pesquisa e o plano original.
> Regras de trânsito e sanidade variam por estado. Antes de fixar validações, confirme com a
> agência de defesa agropecuária do seu estado.
 
---
 
## 1. Resumo da pesquisa
 
| Espécie | Identificação usada | Observação |
|---|---|---|
| Bovinos | Brinco e/ou botton oficial, código único (PNIB/SISBOV) | Obrigatoriedade gradual, com prazo final em 2033 |
| Bubalinos | Igual aos bovinos | O PNIB cobre bovinos **e** búfalos |
| Aves, passeriformes e ornamentais | Anilha inviolável e numerada (SISPASS/IBAMA) | Vinculada ao CTF do criador |
| Aves, produção (frango, galinha, peru) | Lote, núcleo e galpão, mais o registro do estabelecimento | Não é individual; o trânsito usa GTA |
| Suínos | Brinco, tatuagem ou transponder; registro genealógico (ABCS) nos reprodutores | Não encontrei exigência nacional de identificação individual |
| Caprinos e ovinos | Brinco, colar, tatuagem ou bolus eletrônico | Não encontrei exigência nacional de identificação individual |
| Equídeos (equinos, asininos e muares) | Microchip + resenha (passaporte equestre em alguns estados) | Exames de AIE e Mormo ligados ao animal |
 
### Bovinos e bubalinos
- Programa Nacional de Identificação Individual de Bovinos e Búfalos (PNIB), cronograma pela
  Portaria SDA/MAPA nº 1.331, de 21/07/2025.
- Etapas: início entre 2027 e 2029 (animais em manejo sanitário, como vacinação contra brucelose),
  expansão para o restante do rebanho entre 2030 e 2032.
- **A partir de 01/01/2033**, bovinos e búfalos sem identificação individual e sem cadastro no
  sistema oficial não poderão ser movimentados. Os estados podem ser mais restritivos.
- Dispositivos oficiais: amarelos, invioláveis e não reutilizáveis. Modelos: brinco bandeira + botton
  (sem chip), brinco eletrônico, botton eletrônico.
- O SISBOV (sistema atual, voltado a exportação) aceita brinco auricular, botton, dispositivo
  eletrônico ou tatuagem.
 
### Aves
Há dois mundos diferentes, e o sistema precisa distinguir:
 
**a) Passeriformes e criação amadora (SISPASS / IBAMA)**
- Identificação individual por **anilha** inviolável, com numeração sequencial.
- O criador precisa de registro no CTF (Cadastro Técnico Federal).
- A anilha traz CTF do criador, diâmetro e numeração sequencial.
- O formulário de inclusão de ave pede: espécie, anilha, anilha do pai, anilha da mãe e CTF.
 
**b) Avicultura de produção (frango, galinha, peru, postura)**
- Não existe identificação individual. A rastreabilidade é por **lote** (mesma espécie, finalidade
  e idade), **núcleo** e **galpão**.
- O estabelecimento tem registro no Serviço Veterinário Oficial (SVO). Granjas comerciais com
  menos de 1.000 aves fazem cadastro em vez de registro.
- Dados típicos: data de alojamento, nº de aves alojadas e GTA de origem (número e série).
 
### Suínos
- Identificação individual por brinco, tatuagem ou transponder eletrônico.
- Reprodutores e matrizes de genética podem ter **registro genealógico** (ABCS/SRGS), que funciona
  como a "identidade" do animal: desempenho, genealogia, granja e proprietário.
- Na produção comercial, o controle costuma ser por lote ou granja (a confirmar).
 
### Caprinos e ovinos
- Métodos de identificação individual usados: brinco, colar, tatuagem e bolus intra-ruminal.
- Não encontrei um programa nacional que obrigue identificação individual (a confirmar com o MAPA).
- Registro genealógico existe via associações de criadores.
 
### Equídeos e muares
- Muar é um equídeo (junto de equinos e asininos), então pode usar o mesmo formulário.
- Identificação: **microchip** + **resenha** (gráfica e descritiva: pelagem, tipo, raça, fotos).
- **Passaporte equestre**: existe em vários estados, inclusive Goiás, Minas e Mato Grosso, e pode
  substituir a GTA em certos deslocamentos.
- Exames de **AIE** (anemia infecciosa equina) e **Mormo** ficam vinculados ao microchip.
  Validade comum: 60 dias, mas varia por estado.
- Atestado de vacinação contra influenza é exigido para GTA em eventos, leilões e esportes
  (regra de Goiás; outros estados podem diferir).
 
---
 
## 2. Campos propostos por espécie
 
Campos que todas terão: **Espécie**, **Nome** (opcional), **Raça**, **Sexo**, **Nascimento**, **Peso**.
A identificação principal é o campo único (não pode repetir dentro da espécie).
 
| Espécie | Identificação principal (única) | Campos específicos |
|---|---|---|
| Bovinos | Nº do brinco | Tipo do dispositivo (brinco, botton, eletrônico), Brinco da mãe (opcional) |
| Bubalinos | Nº do brinco | Igual aos bovinos |
| Aves, anilha | Nº da anilha | Espécie da ave, Diâmetro, CTF do criador, Anilha do pai, Anilha da mãe, Origem (nascida no criadouro ou nota fiscal) |
| Aves, produção | Identificação do lote | Núcleo, Galpão, Finalidade (corte ou postura), Nº de aves alojadas, Data de alojamento, GTA de origem, Registro do estabelecimento |
| Suínos | Brinco ou tatuagem | Tipo de identificação, Categoria (reprodutor, matriz, terminação), Registro genealógico ABCS (opcional), Granja ou lote |
| Caprinos e ovinos | Brinco ou outro identificador | Espécie (caprino ou ovino), Tipo de identificação (brinco, colar, tatuagem, bolus), Registro genealógico (opcional) |
| Equídeos e muares | Nº do microchip | Espécie (equino, asinino, muar), Pelagem, Sinais particulares, Nº do passaporte equestre, Data do exame de AIE, Data do exame de Mormo, Data da vacina de influenza, Registro genealógico (opcional) |
 
---
 
## 3. Proposta de interface e dados
 
**Fluxo:** Cadastrar Animal → grade de cartões com as espécies → formulário da espécie escolhida
(com botão Voltar).
 
**Dados:**
- Manter um único `animais.json`, adicionando a chave `"Espécie"` em cada registro.
- Registros antigos (que não têm espécie) seriam migrados como **Bovinos**.
- A unicidade passa a ser por **espécie + identificação** (o brinco 101 de bovinos não conflita com
  o 101 de bubalinos).
- Cada espécie é descrita por uma configuração, para não repetir código de tela:
 
```python
ESPECIES = {
    "Bovinos": {
        "identificacao": "Brinco",
        "campos": [
            # (chave, rótulo, tipo, obrigatório)
            ("Brinco", "Nº do brinco", "inteiro", True),
            ("Dispositivo", "Tipo de dispositivo", "escolha:Brinco|Botton|Eletrônico", True),
            ("Nome", "Nome", "texto", False),
            ("Raça", "Raça", "texto", True),
            ("Sexo", "Sexo", "escolha:Macho|Fêmea", True),
            ("Nascimento", "Data de nascimento", "data", True),
            ("Peso", "Peso (kg)", "decimal", True),
        ],
    },
    # Bubalinos, Aves, Suínos, Caprinos/Ovinos e Equídeos seguem o mesmo molde.
}
```
 
---
 
## 4. Decisões para a próxima conversa
 
1. **Idade ou data de nascimento?** A idade muda com o tempo; a data de nascimento não.
2. **Caprinos e ovinos juntos** (um cartão, com escolha da espécie) **ou separados?**
3. **Muares dentro de Equídeos** (sugerido) **ou cartão próprio?**
4. **Aves:** abrir uma segunda pergunta ("anilha" ou "produção") depois de escolher o cartão?
5. **Validações por espécie:** formato do número do brinco, do microchip e da anilha.
6. **Prazos de exames** (AIE e Mormo): só registrar a data, ou calcular e avisar o vencimento?
7. **Lista, consulta e remoção:** filtrar por espécie? Quais colunas mostrar em cada uma?
8. Quais campos acima são realmente úteis na sua rotina? Dá para cortar o que for demais.
 
---
 
## 6. Decisões adotadas na implementação (20/12/2026)
 
As decisões em aberto da seção 4 foram resolvidas com estes padrões. Todas são fáceis de mudar,
porque cada espécie é descrita pela configuração `ESPECIES` em `sistema/animais.py`.
 
1. **Idade (anos)** foi mantida, para continuar compatível com os dados que já existiam.
2. **Caprinos e Ovinos** ficaram juntos, com um campo para escolher a espécie.
3. **Equídeos e Muares** ficaram juntos, com um campo para escolher equino, asinino ou muar.
4. **Aves** abrem uma segunda escolha: "Aves com anilha" ou "Aves de produção".
5. **Validações:** campos obrigatórios, números, datas (dd/mm/aaaa) e opções. Ainda **não há** validação do
   formato do número do brinco, do microchip ou da anilha.
6. **Exames (AIE e Mormo):** só a data é registrada. Não há cálculo nem aviso de vencimento.
7. **Lista:** filtro por espécie, com colunas diferentes para cada uma. A consulta mostra todos os campos.
8. **Dados antigos:** registros sem espécie são tratados como **Bovinos** (a migração acontece ao carregar
   e é gravada no próximo salvamento).
9. A identificação é única **dentro de cada espécie** (o brinco 101 de bovinos não conflita com o de bubalinos).
 
Possíveis próximos passos: validar formatos de identificação, avisar vencimento de exames, editar um animal
já cadastrado e trocar idade por data de nascimento.
 
---
 
## 5. Fontes consultadas
 
- MAPA, Plano PNIB 2025–2032: https://www.gov.br/agricultura/pt-br/assuntos/sanidade-animal-e-vegetal/saude-animal/rastreabilidade-animal/pnib-1/PNIBVersofinalDEFESOELEITORAL.pdf
- CNA, cronograma do PNIB: https://cnabrasil.org.br/noticias/governo-federal-define-cronograma-para-identificacao-individual-obrigatoria-de-bovinos-e-bubalinos
- CNA/FAEP, dispositivos oficiais: https://cnabrasil.org.br/noticias/bovinos-e-bufalos-rastreabilidade-individual-fortalece-defesa-sanitaria-do-parana
- IBAMA, IN nº 1/2003 (SISPASS e anilhas): https://www.normasbrasil.com.br/norma/instrucao-normativa-1-2003_75028.html
- Licença com padrão de anilha (CTF, diâmetro, sequência): https://licenciamento.adema.se.gov.br/download-licenca/0000128393
- Formulário de inclusão de ave (anilha, pai, mãe, CTF): https://www.imasul.ms.gov.br/wp-content/uploads/2021/09/TERMO-DE-RESPONSABILIDADE-PARA-SOLICITAR-INCLUSAO-DE-AVE-VIA-NOTA-FISCAL.doc
- MAPA, IN nº 56/2007 (estabelecimentos avícolas): https://www.normasbrasil.com.br/norma/instrucao-normativa-56-2007_76467.html
- MAPA, boletim sanitário de aves (lote, núcleo e GTA): https://www.gov.br/agricultura/pt-br/acesso-a-informacao/participacao-social/consultas-publicas/documentos/Minuta_n238FormulriosSIFeBoletimSanitrio.pdf
- Embrapa, regularização de granjas de pequena escala: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1156975/1/final10056.pdf
- ABCS, registro genealógico de suínos: https://www.noticiasagricolas.com.br/noticia/258307
- Embrapa, caprinos e ovinos: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1010173/1/CNPC2014Nucleos.pdf
- Agrodefesa-GO, sanidade de equídeos e passaporte: https://goias.gov.br/agrodefesa/programa-estadual-de-sanidade1/
- Agência Minas, passaporte sanitário equestre: https://www.agenciaminas.mg.gov.br/noticia/passaporte-sanitario-equestre-moderniza-transito-de-equideos-em-minas
- Lei do Ceará (equídeos = equina, asinina e muar; microchip): https://www2.al.ce.gov.br/legislativo/tramit2026/au141_26.pdf
 