# Gera ads/google-nichos.csv para importar no Google Ads Editor (Conta > Importar > Do arquivo).
# Valida: títulos <= 30, descrições <= 90, caminhos <= 15, 15 títulos e 4 descrições por anúncio,
# títulos e descrições sem repetição dentro do grupo e sem palavras proibidas.
# Uso: python ads/gerar_google_nichos.py   (na raiz do repositório)
import csv
from pathlib import Path

CAMPANHA = "Notinha | Pesquisa | Nichos"
ORCAMENTO = "[ORÇAMENTO]"  # trocar pelo valor diário em reais antes de importar (ex.: 30.00)
CPC_MAX = "4.00"
SITE = "https://usenotinha.com.br"
PROIBIDAS = ["grátis", "gratis", "gratuito", "disciplina", "tempo real", "seu negócio", "anti-planilha"]

COLUNAS = ["Campaign", "Campaign Type", "Budget", "Budget type", "Bid Strategy Type", "Maximum CPC bid limit",
           "Networks", "Languages", "Location", "Ad Group", "Keyword", "Criterion Type", "Ad type", "Final URL"] + \
          [f"Headline {i}" for i in range(1, 16)] + [f"Description {i}" for i in range(1, 5)] + \
          ["Path 1", "Path 2", "Status"]

GRUPOS = [
  dict(nome="Pensão", pagina="pensao", utm="pensao", path=("pensao", "comprovar"),
    palavras=["prestação de contas pensão alimentícia", "prestação de contas pensão", "como comprovar gastos com filho", "comprovar gastos pensão alimentícia"],
    titulos=["Prestação de Contas da Pensão", "Comprove Cada Gasto do Filho", "Foto da Nota no WhatsApp", "PDF com as Fotos das Notas",
             "Comprovantes da Pensão", "Planilha do Mês no seu Drive", "Escola, Remédio e Mercado", "Sem Nota Perdida na Gaveta",
             "Teste o Jeito por 7 Dias", "Sem App para Baixar", "Sem Senha de Banco", "Pronto para Mostrar ao Juiz",
             "Cada Nota Vira uma Linha", "Mande a Foto, Ele Organiza", "Pensão Alimentícia em Ordem"],
    descricoes=["Fotografe a nota no WhatsApp e cada gasto da criança vai para a planilha do mês.",
                "As fotos ficam no seu Google Drive. No Premium, PDF do mês com fotos e tabela.",
                "Escola, remédio, roupa: guarde a prova de cada gasto na hora da compra.",
                "Não conecta no banco: só entra o que você manda. Teste o jeito por 7 dias."]),
  dict(nome="Reembolso", pagina="reembolso", utm="reembolso", path=("reembolso", "despesas"),
    palavras=["planilha de reembolso", "planilha de reembolso de despesas", "relatório de despesas"],
    titulos=["Planilha de Reembolso Pronta", "Comprove Cada Despesa", "Foto da Nota no WhatsApp", "PDF com as Fotos das Notas",
             "Relatório de Despesas do Mês", "Nota Não Some Mais da Carteira", "Reembolso Sem Caça ao Papel", "Planilha no seu Google Drive",
             "Data, Loja e Valor Anotados", "Teste o Jeito por 7 Dias", "Sem App para Baixar", "Para Empresa ou Imobiliária",
             "Cada Nota Vira uma Linha", "Mande a Foto, Ele Organiza", "Viagem a Trabalho Comprovada"],
    descricoes=["Fotografe a nota no WhatsApp na hora e ela vai para a planilha do mês, com data e valor.",
                "As fotos ficam no seu Google Drive. No Premium, PDF do mês com fotos e tabela.",
                "Empresa ou imobiliária só devolve com comprovante. Guarde cada nota na hora.",
                "Não conecta no banco: só entra o que você manda. Teste o jeito por 7 dias."]),
  dict(nome="Prestação de contas", pagina="prestacao-de-contas", utm="prestacao_contas", path=("prestar-contas", "curatela"),
    palavras=["prestação de contas curatela", "curatela idoso", "prestação de contas curador", "prestação de contas inventariante", "prestação de contas judicial"],
    titulos=["Prestação de Contas Curatela", "Comprove Cada Gasto ao Juiz", "Foto da Nota no WhatsApp", "PDF com as Fotos das Notas",
             "Curador, Tutor, Inventariante", "Planilha do Mês no seu Drive", "Fim da Caça ao Comprovante", "Contas do Idoso em Ordem",
             "Teste o Jeito por 7 Dias", "Sem Senha de Banco", "Cada Nota Vira uma Linha", "Remédio, Cuidador e Mercado",
             "O Ano Inteiro Separado por Mês", "Mande a Foto, Ele Organiza", "Prestação de Contas Judicial"],
    descricoes=["Fotografe cada nota no WhatsApp e ela vai para a planilha do mês, com a foto no seu Drive.",
                "No Premium, cada mês sai em PDF com as fotos das notas e a tabela, pronto para o juiz.",
                "Curador, tutor e inventariante: guarde o comprovante de cada gasto na hora.",
                "Não conecta no banco: só entra o que você manda. Teste o jeito por 7 dias."]),
  dict(nome="MEI", pagina="mei", utm="mei", path=("mei", "contador"),
    palavras=["controle financeiro mei", "planilha de gastos mei"],
    titulos=["Controle Financeiro do MEI", "Notas do Mês para o Contador", "Foto da Nota no WhatsApp", "PDF com as Fotos das Notas",
             "Planilha de Gastos do MEI", "Gastos e Recebimentos à Parte", "Nada Perdido no Porta-Luvas", "Planilha do Mês no seu Drive",
             "Teste o Jeito por 7 Dias", "Sem App para Baixar", "Cada Nota Vira uma Linha", "Mande a Foto, Ele Organiza",
             "Material, Fornecedor e Pix", "Entregue Tudo ao Contador", "Sem Senha de Banco"],
    descricoes=["Fotografe cada nota no WhatsApp e ela vai para a planilha do mês, pronta para o contador.",
                "As fotos ficam no seu Google Drive. No Premium, PDF do mês com fotos e tabela.",
                "O que você recebe fica em outra aba: recebi 350 serviço. Gasto e receita separados.",
                "Não conecta no banco: só entra o que você manda. Teste o jeito por 7 dias."]),
]

NEGATIVAS = ["grátis", "gratis", "gratuito", "download", "curso", "vaga", "emprego", "calcular", "cálculo", "calculo",
             "valor da pensão", "advogado", "processo", "imposto de renda", "cartão", "passagem", "plano de saúde"]


def validar():
    erros = []
    for g in GRUPOS:
        t, d = g["titulos"], g["descricoes"]
        if len(t) != 15: erros.append(f"{g['nome']}: {len(t)} títulos (precisa 15)")
        if len(d) != 4: erros.append(f"{g['nome']}: {len(d)} descrições (precisa 4)")
        if len(set(t)) != len(t): erros.append(f"{g['nome']}: título repetido")
        if len(set(d)) != len(d): erros.append(f"{g['nome']}: descrição repetida")
        for x in t:
            if len(x) > 30: erros.append(f"{g['nome']}: título com {len(x)} > 30: {x}")
        for x in d:
            if len(x) > 90: erros.append(f"{g['nome']}: descrição com {len(x)} > 90: {x}")
        for x in g["path"]:
            if len(x) > 15: erros.append(f"{g['nome']}: caminho com {len(x)} > 15: {x}")
        for x in t + d:
            if any(p in x.lower() for p in PROIBIDAS): erros.append(f"{g['nome']}: palavra proibida em: {x}")
            if "!" in x: erros.append(f"{g['nome']}: exclamação em: {x}")
    if erros:
        raise SystemExit("ERROS:\n" + "\n".join(erros))


def linhas():
    vazio = {c: "" for c in COLUNAS}
    yield {**vazio, "Campaign": CAMPANHA, "Campaign Type": "Search", "Budget": ORCAMENTO, "Budget type": "Daily",
           "Bid Strategy Type": "Maximize clicks", "Maximum CPC bid limit": CPC_MAX,
           "Networks": "Google search", "Languages": "pt", "Status": "Paused"}
    yield {**vazio, "Campaign": CAMPANHA, "Location": "Brazil"}
    for g in GRUPOS:
        url = f"{SITE}/{g['pagina']}/?utm_source=google&utm_medium=cpc&utm_campaign=nichos&utm_content={g['utm']}"
        yield {**vazio, "Campaign": CAMPANHA, "Ad Group": g["nome"], "Status": "Enabled"}
        for p in g["palavras"]:
            for tipo in ("Phrase", "Exact"):
                yield {**vazio, "Campaign": CAMPANHA, "Ad Group": g["nome"], "Keyword": p, "Criterion Type": tipo, "Status": "Enabled"}
        ad = {**vazio, "Campaign": CAMPANHA, "Ad Group": g["nome"], "Ad type": "Responsive search ad", "Final URL": url,
              "Path 1": g["path"][0], "Path 2": g["path"][1], "Status": "Enabled"}
        for i, x in enumerate(g["titulos"], 1): ad[f"Headline {i}"] = x
        for i, x in enumerate(g["descricoes"], 1): ad[f"Description {i}"] = x
        yield ad
    for n in NEGATIVAS:
        yield {**vazio, "Campaign": CAMPANHA, "Keyword": n, "Criterion Type": "Negative Phrase"}


if __name__ == "__main__":
    validar()
    destino = Path(__file__).with_name("google-nichos.csv")
    with destino.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS)
        w.writeheader()
        n = 0
        for r in linhas():
            w.writerow(r); n += 1
    for g in GRUPOS:
        print(f"{g['nome']}: títulos {min(map(len, g['titulos']))}-{max(map(len, g['titulos']))} car., "
              f"descrições {min(map(len, g['descricoes']))}-{max(map(len, g['descricoes']))} car.")
    print(f"ok {destino} ({n} linhas + cabeçalho)")
