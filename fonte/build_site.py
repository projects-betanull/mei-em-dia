import os, datetime, html, json
OUT=".."; CHECKOUT="https://pay.kiwify.com.br/IJghjr7"; BASE="https://projects-betanull.github.io/mei-em-dia"
SITE="MEI em Dia"; HOJE=datetime.date.today().isoformat()
# Guia em destaque na página inicial (trocar quando houver um tema de prazo mais urgente)
DESTAQUE="mei-2027-o-que-muda"
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#1f2937;line-height:1.7;background:#fafaf9;font-size:17px}
header{background:#1f6f5c;color:#fff;padding:12px 20px}header .in{max-width:760px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;gap:6px 18px}
header .logo{color:#fff;text-decoration:none;font-weight:800;font-size:1.15rem;margin-right:auto}header nav a{color:#e3f1ec;text-decoration:none;font-size:.92rem}header nav a:hover{color:#fff;text-decoration:underline}header nav{display:flex;gap:14px;flex-wrap:wrap}
main{max-width:760px;margin:0 auto;padding:18px 20px 60px}h1{font-size:1.85rem;line-height:1.25;margin:.3em 0 .2em}h2{margin-top:1.8em;color:#1f6f5c;line-height:1.3}h3{font-size:1.05rem;margin:1.3em 0 .3em}
a{color:#1f6f5c}.crumbs{font-size:.85rem;color:#6b7280}.crumbs a{color:#6b7280}.data{font-size:.85rem;color:#6b7280;margin:0 0 1em}
.resumo{background:#fff;border-left:4px solid #1f6f5c;border-radius:8px;padding:14px 18px;margin:18px 0;box-shadow:0 1px 3px rgba(0,0,0,.06)}.resumo>strong{display:block;margin-bottom:4px}.resumo ul{margin:0;padding-left:20px}
.cta{background:#e3f1ec;border:1px solid #b7dccd;border-radius:12px;padding:20px;margin:32px 0}.cta strong{font-size:1.1rem}
.btn{display:inline-block;background:#1f6f5c;color:#fff!important;padding:12px 22px;border-radius:8px;text-decoration:none;font-weight:700;margin-top:10px}.btn2{background:#fff;color:#1f6f5c!important;border:2px solid #1f6f5c}
.mini{background:#f3f4f6;border-radius:8px;padding:12px 16px;margin:24px 0;font-size:.95rem}.gratis{background:#fff8e6;border:1px solid #f2d999;border-radius:12px;padding:16px 18px;margin:28px 0}
table{border-collapse:collapse;width:100%;margin:16px 0;display:block;overflow-x:auto}td,th{border:1px solid #d1d5db;padding:8px;text-align:left}th{background:#f3f4f6}
.lista a{display:block;padding:14px 0;border-bottom:1px solid #e5e7eb;font-weight:600;text-decoration:none}.lista span{display:block;font-weight:400;color:#6b7280;font-size:.95rem}
.rel{margin:36px 0 10px;padding-top:8px;border-top:2px solid #e5e7eb}.rel h2{margin-top:.6em}
.hero{padding:10px 0 4px}.hero p{font-size:1.1rem;color:#374151}.dest{background:#fff;border:2px solid #1f6f5c;border-radius:12px;padding:16px 18px;margin:22px 0}.dest small{color:#1f6f5c;font-weight:700;text-transform:uppercase;letter-spacing:.04em}.dest a{display:block;font-weight:700;font-size:1.1rem;text-decoration:none;margin:4px 0}
.chips{margin:18px 0 6px}.chips a{display:inline-block;background:#fff;border:1px solid #b7dccd;border-radius:999px;padding:6px 13px;margin:0 6px 8px 0;text-decoration:none;font-size:.93rem}.chips a:hover{background:#e3f1ec}
.prazos{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:10px 0 4px}.prazos>div{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:12px 16px;font-size:.92rem}.prazos small{display:block;color:#1f6f5c;font-weight:700;text-transform:uppercase;letter-spacing:.04em;font-size:.75rem}.prazos b{display:block;font-size:1.15rem}.prazos span{color:#4b5563}
.planos{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px;margin:16px 0}.plano{background:#fff;border:1px solid #d1d5db;border-radius:12px;padding:16px;display:flex;flex-direction:column}.plano.top{border:2px solid #1f6f5c;box-shadow:0 2px 8px rgba(31,111,92,.15)}.plano small{color:#1f6f5c;font-weight:700;text-transform:uppercase;font-size:.75rem;letter-spacing:.04em}.plano strong{font-size:1.05rem;line-height:1.3}.preco{font-size:1.5rem;font-weight:800;margin:6px 0}.preco small{display:block;font-size:.8rem;text-transform:none;letter-spacing:0;color:#6b7280;font-weight:400}.plano ul{padding-left:18px;margin:4px 0 8px;font-size:.92rem;flex:1}.plano .btn{text-align:center}
.novo{font-style:normal;background:#fff3cd;color:#8a5a00;border-radius:6px;padding:1px 7px;font-size:.75rem;font-weight:700;vertical-align:middle}
@media(max-width:560px){.prazos{grid-template-columns:1fr}h1{font-size:1.6rem}.chips a{font-size:.85rem;padding:5px 10px;margin:0 4px 6px 0}header nav{gap:4px 12px}}
footer{text-align:center;color:#6b7280;font-size:.85rem;padding:30px 20px;border-top:1px solid #e5e7eb}footer a{color:#6b7280}.aviso{font-size:.85rem;color:#6b7280}"""
CHECKOUT2="https://pay.kiwify.com.br/YThmb2o"
# Combo (MEI + Financeira). Preço: R$ 44,90 desde 1º/12/2026 (foi R$ 39,90 na Black Friday, até 30/11/2026).
CHECKOUT3="https://pay.kiwify.com.br/JJkSEmX"; COMBO_PRECO="44,90"
GRATIS=f"{BASE}/planilha-relatorio-mensal-mei-gratis/"
MESES=["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]
def data_br(iso):
    a,m,d=iso.split("-"); return f"{int(d)} de {MESES[int(m)-1]} de {a}"
def combo_linha(prod="mei"):
    abre="Também é MEI?" if prod=="fin" else "Quer organizar também o dinheiro de casa?"
    return f'<p style="margin:14px 0 0;font-size:.95rem">{abre} <a href="{CHECKOUT3}" rel="nofollow"><strong>Leve as 2 planilhas no combo por R$ {COMBO_PRECO}</strong></a> (separadas saem por R$ 54,80).</p>'
def cta(prod="mei"):
    if prod=="fin": return f"""<div class="cta" id="oferta" style="background:#e8ebf7;border-color:#c5cbeb"><strong>Planilha Financeira Pessoal 2027: faça isso no automático</strong>
<p>Orçamento por categoria com alerta quando estoura, controle de dívidas, metas de economia e painel com gráficos. Funciona no Excel e no Google Planilhas.</p>
<a class="btn" style="background:#3b4a9c" href="{CHECKOUT2}" rel="nofollow">Quero a planilha por R$ 24,90</a>"""+combo_linha("fin")+"</div>"
    return f"""<div class="cta" id="oferta"><strong>Planilha MEI 2027: controle tudo isso automaticamente</strong>
<p>Relatório mensal pronto para imprimir, alerta do limite anual de faturamento, controle do DAS e valores da DASN-SIMEI calculados. Funciona no Excel e no Google Planilhas.</p>
<a class="btn" href="{CHECKOUT}" rel="nofollow">Quero a planilha por R$ 29,90</a>"""+combo_linha()+"</div>"
def mini_cta(prod):
    if prod=="fin": return '<p class="mini">Prefere que as contas se façam sozinhas? A <a href="#oferta">Planilha Financeira Pessoal 2027</a> monta o orçamento por categoria e avisa quando um gasto estoura.</p>'
    return '<p class="mini">Quer que o relatório mensal, o lucro e o limite sejam calculados sozinhos? Veja a <a href="#oferta">Planilha MEI 2027</a>.</p>'
def sim_box():
    return f'<div class="dest"><small>Ferramenta grátis</small><a href="{BASE}/simulador-limite-mei/">Simulador do limite do MEI</a>Digite quanto já faturou e veja quanto ainda pode faturar e se vai estourar o limite até dezembro.</div>'
def gratis_box():
    return f'<div class="gratis"><strong>Grátis: planilha do Relatório Mensal de Receitas Brutas</strong><br>Os 12 meses prontos para preencher e imprimir, com o total anual para a DASN-SIMEI. <a href="{GRATIS}">Baixar a planilha grátis</a></div>'
ORG={"@type":"Organization","name":SITE,"url":f"{BASE}/","logo":f"{BASE}/apple-touch-icon.png"}
def page(slug,title,desc,body,schemas=(),og_img=None,tipo="article"):
    url=f"{BASE}/{slug}" if slug else f"{BASE}/"
    img=og_img or f"{BASE}/og/home.png"
    ld="".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in schemas)
    t=html.escape(title); d=html.escape(desc)
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="google-site-verification" content="w_NTN5a5cFI9a-yrtXuVR_EZzN4_bGfdlxHHK1rwZHU"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{url}">
<link rel="icon" href="{BASE}/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{BASE}/apple-touch-icon.png"><meta name="theme-color" content="#1f6f5c">
<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:type" content="{tipo}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="{SITE}"><meta property="og:locale" content="pt_BR">
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>{ld}</head><body><header><div class="in"><a class="logo" href="{BASE}/">{SITE}</a><nav><a href="{BASE}/#mei">Guias do MEI</a><a href="{BASE}/simulador-limite-mei/">Simulador do limite</a><a href="{BASE}/#financas">Finanças pessoais</a><a href="{GRATIS}">Planilha grátis</a><a href="{BASE}/#planilhas">Planilhas 2027</a></nav></div></header><main>{body}</main>
<footer>{SITE} — guias práticos para o Microempreendedor Individual.<br>Conteúdo informativo; confirme sempre no Portal do Empreendedor (gov.br/mei) ou com um contador.<br><a href="{BASE}/sobre/">Sobre o site e fontes</a> · <a href="{GRATIS}">Planilha grátis</a></footer></body></html>"""

def og_image(nome,titulo):
    """Gera a imagem de compartilhamento (1200x630) só se ainda não existir."""
    path=f"{OUT}/og/{nome}.png"
    if os.path.exists(path): return
    try:
        from PIL import Image, ImageDraw, ImageFont
        os.makedirs(f"{OUT}/og",exist_ok=True)
        im=Image.new("RGB",(1200,630),"#1f6f5c"); dr=ImageDraw.Draw(im)
        def fonte(peso,tam):
            for p in [f"/usr/share/fonts/opentype/inter/Inter-{peso}.otf",f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if peso!='Regular' else ''}.ttf"]:
                if os.path.exists(p): return ImageFont.truetype(p,tam)
            return ImageFont.load_default()
        f1=fonte("Bold",64); f2=fonte("SemiBold",34); f3=fonte("Regular",28)
        dr.rounded_rectangle((70,70,150,150),18,fill="#ffffff"); dr.text((110,110),"M",font=fonte("Bold",56),fill="#1f6f5c",anchor="mm")
        dr.text((175,88),SITE,font=f2,fill="#ffffff")
        linhas=[]; atual=""
        for w in titulo.split():
            teste=(atual+" "+w).strip()
            if dr.textlength(teste,font=f1)>1060: linhas.append(atual); atual=w
            else: atual=teste
        linhas.append(atual); linhas=linhas[:4]
        y=210
        for l in linhas: dr.text((70,y),l,font=f1,fill="#ffffff"); y+=80
        dr.text((70,560),"Guia prático e gratuito para o seu negócio e o seu dinheiro",font=f3,fill="#b7dccd")
        im.save(path,optimize=True)
    except Exception as e:
        print("aviso: imagem og não gerada:",nome,e)

def icones():
    if not os.path.exists(f"{OUT}/favicon.svg"):
        open(f"{OUT}/favicon.svg","w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1f6f5c"/><text x="32" y="45" font-family="Arial,Helvetica,sans-serif" font-size="38" font-weight="700" fill="#fff" text-anchor="middle">M</text></svg>')
    if not os.path.exists(f"{OUT}/apple-touch-icon.png"):
        try:
            from PIL import Image, ImageDraw, ImageFont
            im=Image.new("RGB",(180,180),"#1f6f5c"); dr=ImageDraw.Draw(im)
            p="/usr/share/fonts/opentype/inter/Inter-Bold.otf"
            f=ImageFont.truetype(p,110) if os.path.exists(p) else ImageFont.load_default()
            dr.text((90,92),"M",font=f,fill="#ffffff",anchor="mm"); im.save(f"{OUT}/apple-touch-icon.png",optimize=True)
        except Exception as e: print("aviso: ícone não gerado:",e)

A=[]
A.append(('limite-mei-2027','Limite do MEI em 2027 sobe para R$ 110 mil: o que muda e o que vale em 2026',
'A LC 238/2026 elevou o limite do MEI para R$ 110 mil em 2027 e R$ 140 mil em 2028. Veja o limite de 2026, o cálculo proporcional e o que acontece se passar.',
"""<h1>Limite do MEI em 2027 sobe para R$ 110 mil: o que muda e o que vale em 2026</h1>
<p>O limite de faturamento do MEI mudou pela primeira vez desde 2018. A <strong>Lei Complementar 238/2026</strong>, publicada em 21 de outubro de 2026, eleva o teto para <strong>R$ 110 mil em 2027</strong> e <strong>R$ 140 mil a partir de 2028</strong>. Mas atenção: em 2026 nada muda, e quem passar do limite neste ano continua sujeito às regras antigas.</p>
<h2>Limite do MEI ano a ano</h2>
<table><tr><th>Ano</th><th>Limite anual</th><th>Média por mês</th></tr>
<tr><td>2026</td><td>R$ 81.000</td><td>R$ 6.750</td></tr>
<tr><td>2027</td><td><strong>R$ 110.000</strong></td><td>R$ 9.166,67</td></tr>
<tr><td>A partir de 2028</td><td><strong>R$ 140.000</strong></td><td>R$ 11.666,67</td></tr></table>
<h2>Em 2026, o limite continua sendo R$ 81 mil</h2>
<p>Até 31 de dezembro de 2026 vale o teto de <strong>R$ 81.000</strong>. O novo valor não é retroativo: se você faturar R$ 95 mil em 2026, por exemplo, isso conta como excesso sobre os R$ 81 mil, mesmo que o valor caiba no limite de 2027. Por isso, quem está perto do teto deve planejar com cuidado as vendas de novembro e dezembro.</p>
<h2>Existe limite mensal?</h2>
<p>Não. O controle é anual. A média mensal (R$ 6.750 em 2026 e R$ 9.166,67 em 2027) é só uma referência: você pode faturar mais em dezembro e menos em fevereiro, desde que a soma do ano não passe do teto.</p>
<h2>Limite proporcional para quem abre o MEI no meio do ano</h2>
<p>Quem abre o MEI durante o ano tem limite proporcional aos meses de atividade, contando o mês de abertura. Em 2027, a conta é <strong>R$ 9.166,67 por mês</strong>:</p>
<table><tr><th>Abertura em 2027</th><th>Meses</th><th>Limite no ano (aprox.)</th></tr>
<tr><td>Janeiro</td><td>12</td><td>R$ 110.000</td></tr><tr><td>Abril</td><td>9</td><td>R$ 82.500</td></tr>
<tr><td>Julho</td><td>6</td><td>R$ 55.000</td></tr><tr><td>Outubro</td><td>3</td><td>R$ 27.500</td></tr></table>
<p>Em 2026, a conta continua sendo R$ 6.750 por mês de atividade.</p>
<h2>Passei do limite. E agora?</h2>
<p>A regra dos 20% da Lei Complementar 123/2006 continua valendo, agora sobre o novo teto:</p>
<table><tr><th>Situação</th><th>2026</th><th>2027</th><th>O que acontece</th></tr>
<tr><td>Excesso de até 20%</td><td>até R$ 97.200</td><td>até R$ 132.000</td><td>Continua MEI até dezembro, paga DAS complementar sobre o excesso e vira Microempresa (ME) em janeiro</td></tr>
<tr><td>Excesso acima de 20%</td><td>acima de R$ 97.200</td><td>acima de R$ 132.000</td><td>Desenquadramento retroativo a janeiro do mesmo ano, com impostos recalculados como ME, juros e multa</td></tr></table>
<h2>Faturei mais de R$ 81 mil em 2026. Posso voltar ao MEI em 2027?</h2>
<p>Contadores que analisaram a lei apontam que quem fechar 2026 com faturamento até R$ 110 mil poderá pedir para voltar ao MEI em janeiro de 2027, já que esse é o limite do novo ano. O excesso de 2026, porém, continua tendo as consequências da tabela acima para 2026. Ainda faltam as regras do Comitê Gestor do Simples Nacional sobre a transição: antes de decidir, confirme com um contador.</p>
<h2>Existe alguma condição para o novo limite valer?</h2>
<p>Sim. O art. 3º da lei condiciona a ampliação dos limites a que a perda de arrecadação seja considerada nas leis orçamentárias de 2027 a 2029. Na prática, o novo teto já está na lei, mas vale acompanhar as orientações do Portal do Empreendedor e da Receita Federal no começo de 2027.</p>
<h2>O que mais muda com a LC 238/2026</h2>
<ul><li><strong>Até 2 empregados</strong> a partir de 2027 (hoje é só 1). Veja as regras e o custo no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-pode-ter-funcionario/">MEI pode ter funcionário?</a>.</li>
<li><strong>Perdão das dívidas do INSS do DAS</strong> vencidas até 13/10/2026, de forma automática a partir de 1º de janeiro de 2027. Detalhes no guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI</a>.</li>
<li><strong>Licitações exclusivas para MEI</strong>: órgãos públicos podem fazer compras reservadas a microempreendedores em contratações de menor valor.</li></ul>
<h2>O que entra no cálculo do limite</h2>
<p>Conta o <strong>faturamento bruto</strong>: tudo o que você recebeu com vendas e serviços, com ou sem nota fiscal, sem descontar despesas. Por isso o <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a> precisa somar todas as entradas, não só as notas emitidas.</p>
<h2>Como não ser pego de surpresa</h2>
<ul><li>Lance cada receita assim que ela entrar e preencha o <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal</a> até o dia 20.</li><li>Confira todo mês quanto do limite do ano já foi usado.</li>
<li>Ao passar de 80% do limite, planeje os meses seguintes ou converse com um contador sobre virar ME.</li>
<li>Em 2027, atualize o teto da sua planilha ou aplicativo para R$ 110 mil, ou para o valor proporcional se abriu no meio do ano.</li></ul>
"""))
A.append(("relatorio-mensal-de-receitas-brutas-mei","Relatório Mensal de Receitas Brutas do MEI: o que é e como preencher",
"O que é o relatório mensal de receitas brutas, quem precisa fazer, prazo, como preencher cada campo e por quanto tempo guardar.",
"""<h1>Relatório Mensal de Receitas Brutas do MEI: o que é e como preencher</h1>
<p>O Relatório Mensal de Receitas Brutas é um resumo de tudo o que o MEI faturou no mês. É obrigatório para todo MEI, mas <strong>não é enviado ao governo</strong>: você preenche, assina e guarda, junto com as notas fiscais de compras e de vendas do mês.</p>
<h2>Prazo</h2>
<p>O relatório de cada mês deve ser preenchido até o <strong>dia 20 do mês seguinte</strong>. Guarde os relatórios e as notas por <strong>5 anos</strong>: em caso de fiscalização, eles são a prova do seu faturamento. O prazo é o mesmo do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>, então dá para resolver os dois no mesmo dia.</p>
<h2>Como o relatório é dividido</h2>
<p>O modelo oficial tem três blocos, um para cada tipo de receita, e cada bloco tem três linhas: o que você recebeu <strong>sem documento fiscal</strong> (dispensado de nota), o que recebeu <strong>com nota emitida</strong> e o total do bloco. Ao todo são 10 campos:</p>
<table><tr><th>Campo</th><th>O que informar</th></tr>
<tr><td>I. Revenda de mercadorias (comércio)</td><td>Campos 1 (sem documento fiscal), 2 (com documento fiscal) e 3 (total)</td></tr>
<tr><td>II. Venda de produtos industrializados (indústria)</td><td>Campos 4 (sem documento fiscal), 5 (com documento fiscal) e 6 (total)</td></tr>
<tr><td>III. Prestação de serviços</td><td>Campos 7 (sem documento fiscal), 8 (com documento fiscal) e 9 (total)</td></tr>
<tr><td>Total geral</td><td>Campo 10: soma dos campos 3, 6 e 9</td></tr></table>
<p>Revenda é o que você compra pronto e revende. Indústria é o que você mesmo fabrica (bolos, roupas, artesanato). Se você só presta serviços, deixa os blocos I e II zerados. No fim, o relatório pede local, data e assinatura.</p>
<h2>Exemplo preenchido</h2>
<p>Uma MEI manicure que também revende esmaltes recebeu em março R$ 2.800 de serviços para clientes pessoa física (sem nota), R$ 1.500 de serviços para um salão com CNPJ (com NFS-e) e R$ 900 de revenda de produtos (sem nota). O relatório de março fica assim: campo 1 = R$ 900, campo 3 = R$ 900, campo 7 = R$ 2.800, campo 8 = R$ 1.500, campo 9 = R$ 4.300 e campo 10 = <strong>R$ 5.200</strong>. Os demais ficam zerados.</p>
<p>Se não quiser montar à mão, a <a href="https://projects-betanull.github.io/mei-em-dia/planilha-relatorio-mensal-mei-gratis/">planilha grátis do relatório mensal</a> preenche os 10 campos a partir dos totais do mês.</p>
<h2>Com ou sem nota fiscal?</h2>
<p>Hoje o MEI não precisa emitir nota fiscal quando vende para pessoa física (consumidor final), a não ser que o cliente peça. Para empresas (CNPJ), a nota é obrigatória. Na prestação de serviços, a nota é a NFS-e no padrão nacional. Mesmo sem nota, a receita entra no relatório e conta para o limite anual. Em 2027, com a Reforma Tributária, a regra geral passa a exigir documento fiscal em toda venda, mas nas vendas a pessoa física a própria DASN-SIMEI poderá cumprir esse papel (veja o <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">guia da Reforma Tributária para o MEI</a>). Por isso, separar no relatório o que foi vendido com e sem nota fica ainda mais importante.</p>
<h2>Erros comuns</h2>
<ul><li>Lançar só o que teve nota e esquecer as vendas em dinheiro ou Pix.</li><li>Descontar despesas: o relatório é de receita <em>bruta</em>.</li><li>Deixar para preencher tudo em maio, na hora da <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">declaração anual (DASN-SIMEI)</a>.</li></ul>
"""))
A.append(('das-mei-valor-vencimento','DAS MEI 2026 e 2027: valor, vencimento, atraso e perdão das dívidas',
'Valor do DAS MEI em 2026, previsão para 2027, vencimento no dia 20, multa por atraso, parcelamento e o perdão das dívidas do INSS do MEI pela LC 238/2026.',
"""<h1>DAS MEI 2026 e 2027: valor, vencimento, atraso e perdão das dívidas</h1>
<p>O DAS (Documento de Arrecadação do Simples Nacional) é o imposto mensal fixo do MEI. Ele junta, numa guia só, a contribuição para o INSS e os impostos da sua atividade, e é devido todo mês, mesmo nos meses sem faturamento. Este guia mostra quanto custa em 2026, a previsão para 2027, o que acontece se atrasar e como funciona o perdão de dívidas aprovado em outubro de 2026.</p>
<h2>Como o valor do DAS é calculado</h2>
<ul><li><strong>INSS:</strong> 5% do salário mínimo. É o que garante aposentadoria por idade, auxílio por incapacidade, salário-maternidade e pensão para a família.</li>
<li><strong>ICMS: R$ 1</strong>, para comércio e indústria.</li><li><strong>ISS: R$ 5</strong>, para serviços.</li></ul>
<p>ICMS e ISS são valores fixos. Toda mudança anual vem da parte do INSS, que acompanha o salário mínimo. O MEI caminhoneiro tem regra própria: a parte do INSS é de 12% do salário mínimo.</p>
<h2>Valor do DAS em 2026</h2>
<p>Com o salário mínimo de R$ 1.621, a parte do INSS é de R$ 81,05:</p>
<table><tr><th>Atividade</th><th>Composição</th><th>DAS 2026</th></tr>
<tr><td>Comércio ou indústria</td><td>R$ 81,05 + R$ 1</td><td><strong>R$ 82,05</strong></td></tr>
<tr><td>Serviços</td><td>R$ 81,05 + R$ 5</td><td><strong>R$ 86,05</strong></td></tr>
<tr><td>Comércio e serviços</td><td>R$ 81,05 + R$ 1 + R$ 5</td><td><strong>R$ 87,05</strong></td></tr></table>
<h2>Quanto vai ser o DAS em 2027?</h2>
<p>O valor depende do salário mínimo de 2027, que só é oficializado por decreto no fim de dezembro, depois da inflação de novembro. A proposta de Orçamento enviada ao Congresso projeta <strong>R$ 1.741</strong>. Se esse valor for confirmado, o DAS fica assim:</p>
<table><tr><th>Atividade</th><th>DAS 2027 (previsão)</th></tr>
<tr><td>Comércio ou indústria</td><td>R$ 88,05</td></tr><tr><td>Serviços</td><td>R$ 92,05</td></tr><tr><td>Comércio e serviços</td><td>R$ 93,05</td></tr></table>
<p>O valor novo vale a partir da guia de <strong>janeiro de 2027</strong>, paga em fevereiro. Como 20 de fevereiro de 2027 cai num sábado, essa primeira guia vence em 22 de fevereiro. Esta página será atualizada quando o decreto sair.</p>
<p>Há ainda um detalhe da Reforma Tributária: a Resolução CGSN 190/2026 prevê, a partir de 2027, uma parcela fixa de <strong>CBS e IBS de R$ 1,00 por mês</strong> (R$ 0,994 + R$ 0,006) no DAS do MEI, ao lado do ICMS e do ISS. Se ela entrar em todas as guias, cada valor da tabela acima sobe R$ 1. Em 21 de dezembro, porém, um acordo homologado no STF <strong>adiou a cobrança da CBS e do IBS para 1º de março de 2027</strong>, e ainda não há orientação oficial sobre como ficam as guias do MEI de janeiro e fevereiro. O DAS continua sendo devido nesses meses, e o reajuste pelo salário mínimo não muda. A composição exata por atividade será confirmada na guia gerada no Portal do Empreendedor. Veja o que mais muda no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a>.</p>
<h2>Vencimento</h2>
<p>O DAS vence no <strong>dia 20 de cada mês</strong> e se refere ao mês anterior: o DAS de março vence em 20 de abril. Se o dia 20 cair em fim de semana ou feriado, o prazo passa para o dia útil seguinte. Em novembro de 2026, por exemplo, o dia 20 é feriado nacional (Dia da Consciência Negra) e cai numa sexta-feira, então o DAS de outubro vence na <strong>segunda-feira, 23 de novembro</strong>. Aproveite a data para preencher também o <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal de receitas</a> do mês anterior, que tem o mesmo prazo.</p>
<h2>Como pagar</h2>
<ol><li>Acesse o Portal do Empreendedor (gov.br/mei) ou o app MEI e entre em "Pagamento de contribuição mensal (DAS)".</li>
<li>Informe o CNPJ, escolha o ano e marque os meses que quer pagar.</li>
<li>Gere a guia e pague por Pix (QR Code na própria guia), boleto ou internet banking.</li></ol>
<p>Também dá para cadastrar o <strong>débito automático</strong> no portal, o que evita esquecimentos. E vale incluir o DAS no seu <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro mensal</a> como uma despesa fixa.</p>
<h2>E se atrasar?</h2>
<ul><li><strong>Multa de 0,33% por dia</strong> de atraso, limitada a 20% do valor da guia. Num DAS de R$ 86,05, a multa chega ao teto de R$ 17,21 com cerca de 61 dias.</li>
<li><strong>Juros pela taxa Selic</strong>, acumulada a partir do mês seguinte ao vencimento, mais 1% no mês do pagamento.</li>
<li>Os meses sem pagamento <strong>não contam</strong> para os benefícios do INSS.</li>
<li>Dívidas acumuladas vão para a Dívida Ativa (a parte federal, com a PGFN; ICMS e ISS, com o estado e o município) e o CNPJ pode ser cancelado.</li></ul>
<p>A guia gerada no portal depois do vencimento já vem com multa e juros calculados.</p>
<h2>Perdão das dívidas do DAS (LC 238/2026)</h2>
<p>A Lei Complementar 238/2026 perdoou as dívidas da <strong>parte do INSS do DAS vencidas até 13 de outubro de 2026</strong>, com juros e multas, estejam ou não na Dívida Ativa, inclusive as que estão em parcelamento ou em cobrança na Justiça. Pontos importantes:</p>
<ul><li><strong>É automático.</strong> Segundo a PGFN e a Receita Federal (Portaria nº 740/2026), não é preciso fazer pedido: o cancelamento será feito nos sistemas a partir de 1º de janeiro de 2027.</li>
<li><strong>ICMS e ISS não entram.</strong> Essas partes continuam sendo cobradas.</li>
<li><strong>Há uma condição:</strong> quem continuar MEI precisa pagar em dia o DAS das <strong>competências de janeiro a junho de 2027</strong>, ou seja, as guias que vencem de fevereiro a julho de 2027. Atrasar nesse período pode cancelar o perdão, e a dívida antiga volta a ser cobrada.</li>
<li><strong>A data é 13 de outubro.</strong> Algumas manchetes publicadas em 13 de novembro falaram em dívidas "vencidas até esta sexta-feira (13)", o que fez muita gente entender 13 de novembro. A lei e a portaria falam em 13 de outubro de 2026: o DAS de setembro, que venceu em 20 de outubro, já fica de fora.</li>
<li>Quem já pagou não recebe o dinheiro de volta.</li>
<li>Perdoar a dívida não é o mesmo que pagar a contribuição. Se esses meses fazem diferença para a sua aposentadoria ou para algum benefício, consulte o INSS antes de contar com eles.</li></ul>
<p>Você pode consultar suas pendências no Portal de Serviços da Receita Federal (dívidas ainda não inscritas) e no Regularize, da PGFN (dívidas em Dívida Ativa).</p>
<h2>Como parcelar o DAS atrasado</h2>
<p>Dívidas que não entram no perdão (ICMS, ISS e guias vencidas depois de 13/10/2026) podem ser parceladas no Portal do Simples Nacional, em "Parcelamento - Microempreendedor Individual". Se a dívida já estiver na Dívida Ativa, o parcelamento é feito pelo Regularize.</p>
<h2>Dicas para nunca mais atrasar</h2>
<ul><li>Ative o débito automático ou um lembrete fixo para o dia 15.</li>
<li>Separe o valor do DAS na conta da empresa assim que receber o primeiro pagamento do mês.</li>
<li>Pague mesmo nos meses fracos: o DAS é fixo e não depende do faturamento.</li></ul>
"""))
A.append(('dasn-simei-declaracao-anual-mei','DASN-SIMEI 2027: prazo, passo a passo e como fazer a declaração anual do MEI',
'A DASN-SIMEI referente a 2026 vai até 31 de maio de 2027. Veja quem precisa entregar, o que informar, o passo a passo, a multa por atraso e como corrigir erros.',
"""<h1>DASN-SIMEI 2027: prazo, passo a passo e como fazer a declaração anual do MEI</h1>
<p>A DASN-SIMEI é a declaração anual do MEI. Nela você informa quanto faturou no ano anterior, separando comércio e indústria de serviços, e se teve empregado. É rápida de fazer, mas quem perde o prazo paga multa e fica com o CNPJ irregular. Veja tudo o que precisa para entregar a declaração de 2027 sem erro.</p>
<h2>Prazo da DASN-SIMEI em 2027</h2>
<p>A declaração referente ao ano de 2026 deve ser entregue até <strong>31 de maio de 2027</strong> (segunda-feira). Ela já pode ser enviada a partir do começo de janeiro: não há vantagem em esperar o fim do prazo.</p>
<p>Quem dá baixa no MEI entrega a <strong>DASN-SIMEI de extinção</strong>, com prazo próprio:</p>
<table><tr><th>Baixa do MEI</th><th>Prazo da declaração de extinção</th></tr>
<tr><td>Entre janeiro e abril</td><td>Até o último dia de junho do mesmo ano</td></tr>
<tr><td>De maio em diante</td><td>Até o último dia do mês seguinte ao da baixa</td></tr></table>
<h2>Quem precisa entregar</h2>
<ul><li>Todo MEI que esteve ativo em 2026, mesmo que por poucos meses.</li>
<li>Quem <strong>não faturou nada</strong>: nesse caso, informa R$ 0,00.</li>
<li>Quem abriu o MEI durante 2026: declara o faturamento do período em que esteve ativo.</li></ul>
<h2>O que você vai informar</h2>
<table><tr><th>Campo</th><th>De onde vem</th></tr>
<tr><td>Receita bruta total do ano</td><td>Soma dos 12 <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatórios mensais</a></td></tr>
<tr><td>Parte de comércio, indústria e transporte de cargas</td><td>Blocos de revenda e indústria dos relatórios</td></tr>
<tr><td>Parte de serviços</td><td>Bloco de prestação de serviços</td></tr>
<tr><td>Teve empregado?</td><td>Sim ou não</td></tr></table>
<p>A receita bruta é tudo o que entrou com vendas e serviços, <strong>com ou sem nota fiscal</strong>, sem descontar despesas. Quem preencheu os relatórios mensais em dia já tem tudo pronto: é só somar. Se não preencheu, junte extratos, notas emitidas e anotações de vendas em dinheiro e Pix antes de começar.</p>
<h2>Passo a passo para enviar</h2>
<ol><li>Acesse o Portal do Empreendedor (gov.br/mei) ou o app MEI e entre em "Declaração Anual de Faturamento (DASN-SIMEI)".</li>
<li>Informe o CNPJ e escolha o ano-calendário <strong>2026</strong>.</li>
<li>Digite a receita bruta total e, dentro dela, quanto veio de comércio e indústria. O restante corresponde aos serviços.</li>
<li>Responda se teve empregado em 2026.</li>
<li>Confira o resumo, transmita e salve o <strong>recibo de entrega</strong> em PDF.</li></ol>
<p>Se o faturamento passou do limite, o próprio sistema gera o DAS complementar sobre o excesso.</p>
<h2>Faturamento acima do limite</h2>
<p>Na declaração de 2027 (ano-base 2026) ainda vale o limite de <strong>R$ 81 mil</strong>. O teto de R$ 110 mil só vale para o faturamento de 2027, que será declarado em 2028.</p>
<table><tr><th>Faturamento em 2026</th><th>O que acontece</th></tr>
<tr><td>Até R$ 81.000</td><td>Declaração normal, sem imposto extra</td></tr>
<tr><td>De R$ 81.000,01 a R$ 97.200</td><td>DAS complementar sobre o excesso e passagem para Microempresa em janeiro de 2027</td></tr>
<tr><td>Acima de R$ 97.200</td><td>Desenquadramento retroativo a janeiro de 2026; procure um contador</td></tr></table>
<p>Veja as regras novas no guia do <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite do MEI em 2027</a>.</p>
<h2>Multa por atraso</h2>
<p>Entregar depois do prazo gera multa de <strong>2% ao mês</strong> (ou fração) sobre os impostos declarados, limitada a 20%, com <strong>valor mínimo de R$ 50</strong>. A guia da multa (DARF) sai junto com o recibo, na hora da transmissão. Há redução de 50% para quem entrega antes de qualquer intimação e paga no prazo da notificação, mas confira o valor que aparece na sua guia. Enquanto a declaração não é entregue, o MEI fica irregular e não consegue emitir as <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">guias DAS</a> dos períodos seguintes.</p>
<h2>Errei a declaração. Como corrigir?</h2>
<p>É só enviar uma <strong>declaração retificadora</strong> para o mesmo ano, pelo mesmo serviço. Ela substitui a anterior por completo, então preencha todos os campos de novo, não só o que mudou.</p>
<h2>DASN-SIMEI não é imposto de renda</h2>
<p>A DASN-SIMEI é a declaração da empresa. A declaração de imposto de renda da pessoa física é outra obrigação, com prazo próprio, e depende das suas rendas como pessoa (inclusive a parte do lucro do MEI que não é isenta). Veja como calcular essa parte no guia <a href="https://projects-betanull.github.io/mei-em-dia/imposto-de-renda-mei-parcela-isenta-2027/">parcela isenta do MEI no Imposto de Renda 2027</a>.</p>
<h2>Erros que mais acontecem</h2>
<ul><li>Informar só o valor das notas emitidas e esquecer vendas em dinheiro e Pix.</li><li>Informar o lucro em vez do faturamento bruto.</li>
<li>Misturar receitas de comércio e de serviços.</li><li>Deixar para o último dia e enfrentar o portal lento.</li>
<li>Passar do limite e só perceber na hora da declaração.</li></ul>
"""))
A.append(("nota-fiscal-mei","Nota fiscal MEI: quando é obrigatória e como emitir (e o que muda em 2027)",
"Quando o MEI precisa emitir nota fiscal, a diferença entre NFS-e e NF-e, como emitir pelo emissor nacional e a mudança prevista para 2027.",
"""<h1>Nota fiscal MEI: quando é obrigatória e como emitir (e o que muda em 2027)</h1>
<p>Nota fiscal é uma das maiores dúvidas de quem é MEI. A regra geral é simples, mas existe uma mudança importante prevista para 2027 que vale acompanhar desde já.</p>
<h2>Quando a nota é obrigatória hoje</h2>
<table><tr><th>Situação</th><th>Nota fiscal</th></tr>
<tr><td>Venda ou serviço para empresa (CNPJ)</td><td>Obrigatória</td></tr>
<tr><td>Venda ou serviço para órgão público</td><td>Obrigatória</td></tr>
<tr><td>Venda ou serviço para pessoa física (CPF)</td><td>Só se o cliente pedir</td></tr></table>
<p>Mesmo quando a nota não é obrigatória, o valor recebido conta como faturamento e entra no <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal</a> e no <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite anual de faturamento</a> (R$ 81 mil em 2026 e R$ 110 mil a partir de 2027).</p>
<h2>NFS-e ou NF-e?</h2>
<ul><li><strong>NFS-e (serviços):</strong> o MEI prestador de serviços emite pelo <strong>Emissor Nacional da NFS-e</strong> (site nfse.gov.br ou app NFS-e Mobile), com login gov.br. É gratuito. Desde 1º/11/2026, ME e EPP do Simples também usam esse emissor (veja <a href="https://projects-betanull.github.io/mei-em-dia/nfs-e-nacional-simples-nacional-novembro-2026-mei/">o que mudou em novembro</a>).</li>
<li><strong>NF-e (produtos):</strong> quem vende mercadorias emite a nota de produto, que depende de credenciamento na Secretaria da Fazenda do seu estado e de um sistema emissor autorizado.</li></ul>
<p>Quem vende produtos e serviços pode precisar dos dois tipos.</p>
<h2>Como emitir a NFS-e, passo a passo</h2>
<ol><li>Acesse o Emissor Nacional com sua conta gov.br (nível prata ou ouro).</li>
<li>No primeiro acesso, confira os dados do seu CNPJ.</li>
<li>Clique em emitir nota e informe os dados do cliente (CPF ou CNPJ).</li>
<li>Escolha o código do serviço que corresponde ao que você fez, descreva o serviço e informe o valor.</li>
<li>No campo "Valor aproximado dos tributos", marque "Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)". Veja o motivo no guia do <a href="https://projects-betanull.github.io/mei-em-dia/valor-aproximado-dos-tributos-nfs-e-mei/">valor aproximado dos tributos na NFS-e do MEI</a>.</li>
<li>Confira tudo e emita. O PDF e o XML ficam salvos no sistema.</li></ol>
<p>Dica: cadastre como favoritos os clientes e serviços que se repetem. A emissão cai para menos de um minuto.</p>
<h2>O que muda em 2027</h2>
<table><tr><th>Cliente</th><th>Até 31/12/2026</th><th>A partir de 1º/1/2027</th></tr>
<tr><td>Empresa (CNPJ) ou órgão público</td><td>Nota obrigatória</td><td>Nota obrigatória</td></tr>
<tr><td>Pessoa física (CPF)</td><td>Só se o cliente pedir</td><td>Regra geral exige documento fiscal, mas a DASN-SIMEI poderá cumprir esse papel; se o cliente pedir a nota, emita</td></tr></table>
<p>A mudança vem da Resolução CGSN 190/2026, ajustada em outubro pela Resolução CGSN 195/2026. Para mercadorias, a recomendação passa a ser a Nota Fiscal Fácil. A explicação completa, com o que ainda depende de regulamentação, está no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a>. Na prática, quem registra toda venda no controle mensal, separando clientes pessoa física e empresa, vai sentir muito menos a mudança.</p>
<h2>Erros comuns</h2>
<ul><li>Não emitir para empresas por achar que é opcional.</li><li>Usar um código de serviço que não corresponde à atividade.</li>
<li>Lançar no controle só o que teve nota e esquecer vendas por Pix ou dinheiro.</li></ul>
"""))
A.append(('mei-pode-ter-funcionario','MEI pode ter funcionário? Em 2027 passam a ser 2: regras, custo e como contratar',
'Em 2026 o MEI pode ter 1 funcionário; a partir de 2027, até 2 (LC 238/2026). Veja o salário permitido, os encargos de 3% de INSS e 8% de FGTS e quanto custa contratar.',
"""<h1>MEI pode ter funcionário? Em 2027 passam a ser 2: regras, custo e como contratar</h1>
<p>Sim. Hoje o MEI pode ter <strong>um empregado</strong> com carteira assinada. Com a Lei Complementar 238/2026, a partir de <strong>1º de janeiro de 2027</strong> esse número sobe para <strong>dois</strong>. Mas há regras de salário e encargos que precisam caber no seu caixa.</p>
<h2>As regras</h2>
<table><tr><th>Período</th><th>Empregados permitidos</th></tr>
<tr><td>Até 31/12/2026</td><td>1</td></tr><tr><td>A partir de 1º/01/2027</td><td>Até 2</td></tr></table>
<ul><li><strong>Salário:</strong> cada empregado recebe o salário mínimo nacional ou o piso da categoria profissional.</li>
<li>Em 2026, contratar um segundo empregado ainda tira a empresa do MEI. Espere janeiro de 2027.</li>
<li>Se um empregado se afastar por motivo legal (licença-maternidade, auxílio por incapacidade), é possível contratar um substituto pelo período do afastamento.</li>
<li>O empregado tem todos os direitos da CLT: férias com 1/3, 13º, FGTS, vale-transporte, aviso prévio.</li>
<li>O registro é feito pelo <strong>eSocial</strong> (módulo simplificado), antes de a pessoa começar a trabalhar.</li></ul>
<h2>Quanto custa por mês</h2>
<p>Sobre o salário, o MEI paga <strong>3% de INSS patronal</strong> e <strong>8% de FGTS</strong>, numa guia única gerada pelo eSocial (DAE):</p>
<table><tr><th>Item</th><th>2026 (mínimo R$ 1.621)</th><th>2027 (previsão R$ 1.741)</th></tr>
<tr><td>Salário</td><td>R$ 1.621,00</td><td>R$ 1.741,00</td></tr><tr><td>INSS patronal (3%)</td><td>R$ 48,63</td><td>R$ 52,23</td></tr>
<tr><td>FGTS (8%)</td><td>R$ 129,68</td><td>R$ 139,28</td></tr><tr><td><strong>Total direto por empregado</strong></td><td><strong>R$ 1.799,31</strong></td><td><strong>R$ 1.932,51</strong></td></tr></table>
<p class="aviso">O salário mínimo de 2027 ainda não foi oficializado; R$ 1.741 é a projeção da proposta de Orçamento.</p>
<p>O INSS do próprio empregado (7,5% na faixa do salário mínimo) é descontado do salário dele, não é custo extra seu.</p>
<h2>O custo que muita gente esquece</h2>
<p>Além do mês a mês, separe todo mês uma reserva para 13º salário, férias com 1/3 e o FGTS sobre eles. Na prática, isso acrescenta cerca de <strong>20% a 25%</strong> ao custo. Considere também vale-transporte e uma provisão para a multa de 40% do FGTS em caso de demissão sem justa causa. Com dois empregados, todos esses valores dobram.</p>
<h2>Vale a pena contratar?</h2>
<p>Faça a conta com seus números: cada empregado precisa gerar mais lucro do que custa. Se seu lucro médio mensal for de R$ 3 mil, por exemplo, um custo total perto de R$ 2.200 consome quase tudo. Olhe o lucro dos últimos meses, não só o faturamento (o <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">guia de controle financeiro</a> mostra como calcular).</p>
<p>Lembre também do <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite de faturamento</a>, que sobe para R$ 110 mil em 2027. Crescer com funcionário costuma aproximar o MEI do teto. Se isso for acontecer, vale conversar com um contador sobre virar Microempresa.</p>
"""))
A.append(("controle-financeiro-mei","Controle financeiro para MEI: passo a passo com exemplo prático",
"Como fazer o controle financeiro do MEI: separar contas, registrar receitas e despesas, calcular o lucro, fechar o mês e acompanhar o limite, com exemplo real.",
"""<h1>Controle financeiro para MEI: passo a passo com exemplo prático</h1>
<p>Muitos MEIs faturam bem e mesmo assim sentem que o dinheiro some. Quase sempre o problema é falta de controle, não de vendas. Sem controle, você não sabe se o negócio dá lucro, quanto pode tirar para você, nem quanto falta para o limite anual (R$ 81 mil em 2026 e R$ 110 mil a partir de 2027).</p>
<p>A boa notícia: o controle financeiro do MEI não precisa de sistema caro nem de conhecimento de contabilidade. Um registro simples, feito com constância, resolve. Este guia mostra o passo a passo e um exemplo completo de um mês.</p>

<h2>Por que o MEI precisa de controle financeiro</h2>
<ul><li><strong>É obrigatório</strong> preencher o <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">Relatório Mensal de Receitas Brutas</a> e guardá-lo por 5 anos. Sem anotar as vendas, não há como preenchê-lo.</li>
<li><strong>A declaração anual (DASN-SIMEI)</strong> pede o faturamento do ano separado em comércio/indústria e serviços. Com controle, é só somar.</li>
<li><strong>O limite de faturamento</strong> é anual. Quem passa dele em mais de 20% tem os impostos do ano inteiro recalculados, com multa.</li>
<li><strong>Saber o lucro real</strong> mostra se o preço está certo, quais gastos pesam mais e quanto você pode retirar sem quebrar o caixa.</li></ul>

<h2>Passo 1: separe a conta da empresa da conta pessoal</h2>
<p>Abra uma conta PJ (muitos bancos digitais oferecem conta gratuita para MEI) e use-a só para o negócio. Pagamentos de clientes, inclusive o Pix, entram nela; gastos do negócio saem dela. Misturar as duas contas é o erro número um, porque torna impossível saber o que é do negócio e o que é seu. Veja como fazer isso no guia <a href="https://projects-betanull.github.io/mei-em-dia/separar-dinheiro-pessoal-e-da-empresa-mei/">como separar o dinheiro pessoal do da empresa</a>.</p>

<h2>Passo 2: registre toda entrada e saída</h2>
<p>Cada venda e cada gasto vira uma linha, com cinco informações:</p>
<table><tr><th>Campo</th><th>Exemplo</th></tr>
<tr><td>Data</td><td>12/03</td></tr>
<tr><td>Tipo</td><td>Receita ou despesa</td></tr>
<tr><td>Categoria</td><td>Serviço, revenda, material, DAS...</td></tr>
<tr><td>Valor</td><td>R$ 150,00</td></tr>
<tr><td>Teve nota fiscal?</td><td>Sim ou não (só para receitas)</td></tr></table>
<p>Registre tudo, inclusive as vendas em dinheiro e por Pix sem nota. O limite e o relatório mensal consideram o <strong>faturamento bruto</strong>, com ou sem nota fiscal. O ideal é lançar no mesmo dia; se não der, separe 10 minutos por semana.</p>

<h2>Passo 3: use categorias de despesa</h2>
<p>Categorias mostram para onde o dinheiro vai. As mais comuns para MEI:</p>
<ul><li><strong>Mercadorias para revenda</strong> ou matéria-prima</li>
<li><strong>Materiais e insumos</strong> usados no serviço</li>
<li><strong>DAS</strong> (o imposto mensal)</li>
<li><strong>Aluguel</strong>, espaço ou coworking</li>
<li><strong>Internet e telefone</strong></li>
<li><strong>Transporte e combustível</strong></li>
<li><strong>Taxas</strong> de maquininha, de plataformas e bancárias</li>
<li><strong>Anúncios</strong> e divulgação</li>
<li><strong>Ferramentas e assinaturas</strong> (aplicativos, programas)</li></ul>
<p>Não crie categorias demais: oito a dez bastam. O que importa é usar sempre as mesmas, para comparar um mês com o outro.</p>

<h2>Passo 4: feche o mês</h2>
<p>Até o dia 20 do mês seguinte, faça três coisas: pague o <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>, preencha o relatório mensal e olhe os números do mês:</p>
<table><tr><th>Indicador</th><th>Como calcular</th><th>O que mostra</th></tr>
<tr><td>Faturamento</td><td>Soma das receitas</td><td>Quanto entrou</td></tr>
<tr><td>Lucro</td><td>Receitas − despesas</td><td>Quanto o negócio realmente ganhou</td></tr>
<tr><td>Margem</td><td>Lucro ÷ receitas</td><td>Quanto sobra de cada R$ 100 vendidos</td></tr>
<tr><td>Uso do limite</td><td>Faturamento acumulado no ano ÷ limite do ano (R$ 81 mil em 2026; R$ 110 mil em 2027)</td><td>Quanto do teto já foi usado</td></tr></table>

<h2>Exemplo prático: um mês de uma MEI</h2>
<p>A Ana é manicure e também revende esmaltes e produtos de cuidado. Em março, ela registrou:</p>
<table><tr><th>Receitas</th><th>Valor</th></tr>
<tr><td>Serviços de manicure e pedicure</td><td>R$ 4.300,00</td></tr>
<tr><td>Revenda de produtos</td><td>R$ 900,00</td></tr>
<tr><td><strong>Total de receitas</strong></td><td><strong>R$ 5.200,00</strong></td></tr></table>
<table><tr><th>Despesas</th><th>Valor</th></tr>
<tr><td>Produtos comprados para revenda</td><td>R$ 520,00</td></tr>
<tr><td>Materiais usados nos atendimentos</td><td>R$ 380,00</td></tr>
<tr><td>DAS (comércio e serviços, 2026)</td><td>R$ 87,05</td></tr>
<tr><td>Aluguel da cadeira no salão</td><td>R$ 600,00</td></tr>
<tr><td>Internet e celular</td><td>R$ 100,00</td></tr>
<tr><td>Transporte</td><td>R$ 180,00</td></tr>
<tr><td>Taxas da maquininha</td><td>R$ 70,00</td></tr>
<tr><td>Anúncios</td><td>R$ 100,00</td></tr>
<tr><td><strong>Total de despesas</strong></td><td><strong>R$ 2.037,05</strong></td></tr></table>
<p><strong>Resultado de março:</strong></p>
<ul><li>Lucro: R$ 5.200,00 − R$ 2.037,05 = <strong>R$ 3.162,95</strong></li>
<li>Margem: 3.162,95 ÷ 5.200 = <strong>cerca de 61%</strong></li>
<li>No relatório mensal: R$ 900 no bloco de revenda e R$ 4.300 no bloco de serviços.</li></ul>
<p>Com o lucro na mão, a Ana decide sua retirada. Se ela tirar 65% do lucro (cerca de R$ 2.050) e deixar o resto (cerca de R$ 1.100) na conta da empresa, forma uma reserva para meses fracos e para repor estoque.</p>
<p>E o limite? Se até agosto o faturamento acumulado dela for de R$ 41.300, ela usou 51% do limite e ainda pode faturar R$ 39.700 até dezembro. No ritmo de R$ 5.200 por mês, chegaria a cerca de R$ 62 mil no ano, dentro do teto.</p>

<h2>Passo 5: defina quanto você vai tirar para você</h2>
<p>Em vez de pegar dinheiro do caixa sempre que precisar, estabeleça uma <strong>retirada fixa por mês</strong>, como se fosse um salário, com base no lucro médio dos últimos meses. Faça uma única transferência para a sua conta pessoal e registre-a como "retirada do dono", não como despesa do negócio. Assim o lucro do mês continua aparecendo certo.</p>

<h2>Passo 6: acompanhe o limite anual todo mês</h2>
<p>O teto do MEI é de R$ 81 mil em 2026 e sobe para R$ 110 mil em 2027 (ou proporcional, se você abriu a empresa no meio do ano). Olhando o acumulado todo mês, você vê com meses de antecedência se vai passar. Ao chegar perto de 80% do limite, planeje os meses seguintes ou converse com um contador. Mais detalhes no guia do <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite do MEI em 2027</a>.</p>

<h2>Erros mais comuns no controle financeiro do MEI</h2>
<ul><li><strong>Anotar só o que teve nota fiscal.</strong> Vendas em dinheiro e Pix também são faturamento.</li>
<li><strong>Confundir faturamento com lucro.</strong> Faturar R$ 6 mil não significa ter R$ 6 mil para gastar.</li>
<li><strong>Esquecer as taxas.</strong> Maquininha, plataformas e tarifas bancárias somam bastante no fim do mês.</li>
<li><strong>Lançar a retirada do dono como despesa.</strong> Isso esconde o lucro real do negócio.</li>
<li><strong>Deixar tudo para maio,</strong> na hora da declaração anual, e tentar lembrar o ano inteiro de uma vez.</li>
<li><strong>Esquecer gastos anuais,</strong> como renovação de equipamentos ou de assinaturas: divida por 12 e reserve todo mês.</li></ul>

<h2>Caderno, aplicativo ou planilha?</h2>
<table><tr><th>Opção</th><th>Vantagem</th><th>Desvantagem</th></tr>
<tr><td>Caderno</td><td>Simples, sem custo</td><td>Não soma nada sozinho e é fácil perder</td></tr>
<tr><td>Aplicativo de gestão</td><td>Muitos recursos</td><td>Costuma cobrar mensalidade</td></tr>
<tr><td>Planilha</td><td>Faz as contas sozinha, sem mensalidade, funciona no celular e os dados ficam com você</td><td>Precisa estar bem montada</td></tr></table>
<p>Para começar sem gastar nada, use a <a href="https://projects-betanull.github.io/mei-em-dia/planilha-relatorio-mensal-mei-gratis/">planilha grátis do relatório mensal</a>. Se quiser que o lucro, o relatório e o limite sejam calculados automaticamente a partir de cada lançamento, a planilha completa está logo abaixo.</p>

"""))
A.append(("separar-dinheiro-pessoal-e-da-empresa-mei","Como o MEI separa o dinheiro pessoal do da empresa (e quanto pode retirar)",
"Por que misturar contas prejudica o MEI, como definir sua retirada mensal, se o lucro do MEI paga imposto de renda e como organizar na prática.",
"""<h1>Como o MEI separa o dinheiro pessoal do da empresa (e quanto pode retirar)</h1>
<p>No MEI, a empresa e a pessoa usam o mesmo nome e, muitas vezes, a mesma conta. Por isso é tão fácil misturar tudo. O resultado: você não sabe se o negócio dá lucro, nem quanto pode gastar sem descapitalizar a empresa.</p>
<h2>Por que separar</h2>
<ul><li>Saber o lucro real do negócio.</li><li>Ter dinheiro para repor estoque e pagar o DAS.</li>
<li>Comprovar renda com mais facilidade (extratos da conta PJ).</li><li>Ter as contas organizadas se o negócio crescer e virar Microempresa.</li></ul>
<h2>Quanto posso retirar?</h2>
<p>Não existe valor fixo por lei. Um jeito prático:</p>
<ol><li>Calcule o lucro médio dos últimos 3 meses (receitas − despesas). Se ainda não tem esses números, comece pelo <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a>.</li>
<li>Defina sua retirada mensal em torno de 60% a 70% desse lucro.</li>
<li>Deixe o restante na conta da empresa como reserva e capital de giro.</li></ol>
<p>Exemplo: lucro médio de R$ 4.000 → retirada de R$ 2.600, com R$ 1.400 ficando no negócio. Revise o valor a cada trimestre.</p>
<h2>A retirada paga imposto de renda?</h2>
<p>A retirada em si não paga imposto na hora. Na declaração do IR da pessoa física, parte do lucro do MEI é isenta (um percentual da receita bruta: 8% no comércio e na indústria, 16% no transporte de passageiros e 32% nos serviços) e o que passar disso é tributável. Para a maioria dos MEIs a conta fecha em imposto zero, mas pode haver obrigação de declarar. O cálculo completo, com exemplos, está no guia <a href="https://projects-betanull.github.io/mei-em-dia/imposto-de-renda-mei-parcela-isenta-2027/">parcela isenta do MEI no Imposto de Renda 2027</a>.</p>
<h2>Como organizar na prática</h2>
<ul><li>Receba sempre na conta PJ, inclusive o Pix dos clientes.</li><li>Pague as contas do negócio sempre pela conta PJ.</li>
<li>Faça uma única transferência por mês para a sua conta pessoal: sua retirada.</li>
<li>Registre essa transferência no controle como "retirada do dono", não como despesa do negócio, para enxergar o lucro real.</li></ul>
"""))
A.append(("planilha-relatorio-mensal-mei-gratis","Planilha grátis: Relatório Mensal de Receitas Brutas do MEI",
"Baixe grátis a planilha do Relatório Mensal de Receitas Brutas do MEI: digite os valores do mês e imprima o relatório no modelo oficial. Excel e Google Planilhas, sem cadastro.",
"""<h1>Planilha grátis: Relatório Mensal de Receitas Brutas do MEI</h1>
<p>Todo MEI precisa preencher e guardar o <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">Relatório Mensal de Receitas Brutas</a>. Para facilitar, montamos uma planilha gratuita: você digita os valores de cada mês em uma tabela e ela monta o relatório no modelo oficial, com os 10 campos, pronto para imprimir e assinar. O download é direto, sem cadastro.</p>
<p><a class="btn" href="https://projects-betanull.github.io/mei-em-dia/arquivos/Relatorio_Mensal_MEI_Gratis.xlsx">Baixar planilha grátis (.xlsx)</a></p>
<h2>O que tem na planilha</h2>
<table><tr><th>Aba</th><th>Para que serve</th></tr>
<tr><td><strong>Valores do ano</strong></td><td>Uma linha por mês, de janeiro a dezembro. Você digita quanto recebeu em comércio, indústria e serviços, com e sem nota fiscal. A planilha soma o total do mês, o acumulado do ano e os valores que a DASN-SIMEI pede.</td></tr>
<tr><td><strong>Relatório para imprimir</strong></td><td>O relatório no modelo oficial. Você escolhe o mês (de 1 a 12) e os 10 campos são preenchidos sozinhos, com o nome da empresa e o CNPJ.</td></tr></table>
<h2>Como usar, passo a passo</h2>
<ol><li><strong>Baixe o arquivo</strong> e abra no Excel. No Google Planilhas, use Arquivo → Importar → Upload.</li>
<li>Na aba "Valores do ano", preencha o <strong>nome da empresa, o CNPJ e o ano</strong>.</li>
<li>Apague os valores de exemplo de janeiro e digite, nas células amarelas, <strong>o que você recebeu em cada mês</strong>, na coluna certa (veja a tabela abaixo).</li>
<li>Vá para a aba "Relatório para imprimir" e digite o <strong>número do mês</strong> (3 para março, por exemplo).</li>
<li><strong>Imprima</strong> (ou salve em PDF), preencha local e data e <strong>assine</strong>.</li>
<li>Guarde o relatório com as notas fiscais do mês por <strong>5 anos</strong>.</li></ol>
<p>O prazo para preencher o relatório de cada mês é o <strong>dia 20 do mês seguinte</strong>, o mesmo do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>.</p>
<h2>Em qual coluna lançar cada receita</h2>
<table><tr><th>Você recebeu por...</th><th>Coluna</th></tr>
<tr><td>Revenda de produtos que comprou prontos, sem emitir nota</td><td>Comércio sem NF</td></tr>
<tr><td>Revenda de produtos, com nota fiscal emitida</td><td>Comércio com NF</td></tr>
<tr><td>Venda de produtos que você mesmo fabrica (bolos, artesanato, roupas), sem nota</td><td>Indústria sem NF</td></tr>
<tr><td>Venda de produtos que você fabrica, com nota</td><td>Indústria com NF</td></tr>
<tr><td>Serviços prestados sem emitir nota</td><td>Serviços sem NF</td></tr>
<tr><td>Serviços com NFS-e emitida</td><td>Serviços com NF</td></tr></table>
<p>Lance o valor <strong>bruto</strong> recebido, sem descontar despesas, taxas de maquininha ou custo de mercadoria. Vendas por Pix e em dinheiro entram do mesmo jeito.</p>
<h2>Exemplo preenchido</h2>
<p>Uma MEI que faz unhas e revende esmaltes recebeu em março: R$ 2.800 de serviços sem nota (clientes pessoa física), R$ 1.500 de serviços com nota (um salão parceiro, com CNPJ) e R$ 900 de revenda sem nota. Na linha de março ela digita:</p>
<table><tr><th>Comércio sem NF</th><th>Serviços sem NF</th><th>Serviços com NF</th><th>Total do mês</th></tr>
<tr><td>R$ 900,00</td><td>R$ 2.800,00</td><td>R$ 1.500,00</td><td><strong>R$ 5.200,00</strong></td></tr></table>
<p>No relatório impresso de março, a planilha preenche: campo 1 (revenda com dispensa de documento fiscal) R$ 900; campo 7 (serviços com dispensa) R$ 2.800; campo 8 (serviços com documento fiscal) R$ 1.500; e campo 10 (total geral) R$ 5.200. Os totais dos blocos (campo 3 = R$ 900 e campo 9 = R$ 4.300) são somados sozinhos, e os demais ficam zerados.</p>
<p>O que significa cada um dos 10 campos, e quem é obrigado a fazer o relatório, está explicado no guia <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">Relatório Mensal de Receitas Brutas: o que é e como preencher</a>.</p>
<h2>Como a planilha ajuda na declaração anual</h2>
<p>Abaixo da tabela, a aba "Valores do ano" mostra três números: <strong>receita total</strong>, <strong>comércio + indústria</strong> e <strong>serviços</strong>. São os valores que a <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">DASN-SIMEI</a> pede. A coluna "Acumulado" também mostra quanto você já faturou no ano, para comparar com o <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite do MEI</a> (R$ 81 mil em 2026 e R$ 110 mil em 2027).</p>
<h2>Quer que a planilha some tudo sozinha?</h2>
<p>Na versão gratuita você precisa somar suas vendas antes de digitar o total do mês. Na versão completa você lança cada venda e despesa uma vez, e ela monta o relatório de qualquer mês, mostra o lucro, avisa quando você chega perto do limite anual e controla o DAS.</p>
"""))

A.append(("como-fazer-orcamento-pessoal","Como fazer um orçamento pessoal que funciona (método 50-30-20)",
"Passo a passo para montar seu orçamento mensal, a regra 50-30-20 adaptada à realidade brasileira e como fazer sobrar dinheiro no fim do mês.",
"""<h1>Como fazer um orçamento pessoal que funciona (método 50-30-20)</h1>
<p>Orçamento não é cortar tudo o que dá prazer. É decidir antes para onde o dinheiro vai, em vez de descobrir depois para onde ele foi.</p>
<h2>1. Descubra quanto entra de verdade</h2>
<p>Use a renda <strong>líquida</strong>: o que cai na conta depois dos descontos. Se a renda varia (comissão, bicos, MEI), use a média dos últimos 3 meses, ou o menor valor deles para ficar mais seguro.</p>
<h2>2. Anote um mês inteiro de gastos</h2>
<p>Antes de planejar, registre tudo por 30 dias: do aluguel ao cafezinho. A maioria das pessoas se surpreende com delivery, assinaturas esquecidas e compras pequenas no cartão.</p>
<h2>3. Divida a renda com a regra 50-30-20</h2>
<table><tr><th>Parte</th><th>Para quê</th><th>Exemplo com R$ 4.000</th></tr>
<tr><td>50%</td><td>Necessidades: moradia, contas, mercado, transporte, saúde</td><td>R$ 2.000</td></tr>
<tr><td>30%</td><td>Desejos: lazer, restaurantes, compras, streaming</td><td>R$ 1.200</td></tr>
<tr><td>20%</td><td>Futuro: <a href="https://projects-betanull.github.io/mei-em-dia/reserva-de-emergencia/">reserva de emergência</a>, investimentos, <a href="https://projects-betanull.github.io/mei-em-dia/como-sair-das-dividas/">quitar dívidas</a></td><td>R$ 800</td></tr></table>
<p>Na realidade brasileira, moradia e mercado costumam passar de 50%. Tudo bem ajustar para 60-30-10 no começo; o importante é ter uma parte fixa para o futuro e ir aumentando.</p>
<h2>4. Transforme em limites por categoria</h2>
<p>Quebre cada parte em categorias com um valor máximo: mercado R$ 900, delivery R$ 200, lazer R$ 250... É o limite por categoria que funciona no dia a dia, porque você sabe na hora se ainda pode gastar.</p>
<h2>5. Pague-se primeiro</h2>
<p>No dia em que o salário cair, transfira a parte do futuro para outra conta ou investimento. O que sobra é o que você pode gastar. Deixar para guardar "o que sobrar" quase sempre resulta em zero.</p>
<h2>6. Revise toda semana</h2>
<p>Uma olhada de 5 minutos por semana para ver quanto já foi gasto em cada categoria evita a surpresa no fim do mês. Se uma categoria estourou, compense em outra no mesmo mês.</p>
<h2>Erros comuns</h2>
<ul><li>Esquecer gastos anuais (IPVA, IPTU, material escolar): divida por 12 e reserve todo mês.</li>
<li>Tratar o limite do cartão como renda.</li><li>Fazer um orçamento apertado demais e desistir na segunda semana.</li></ul>
""","fin"))
A.append(("reserva-de-emergencia","Reserva de emergência: quanto guardar, onde deixar e como começar",
"Quanto deve ter na reserva de emergência, onde guardar com segurança e liquidez, e um plano simples para montar a sua mesmo ganhando pouco.",
"""<h1>Reserva de emergência: quanto guardar, onde deixar e como começar</h1>
<p>A reserva de emergência é o dinheiro que impede que um imprevisto, como desemprego, conserto do carro ou problema de saúde, vire dívida no cartão ou no cheque especial.</p>
<h2>Quanto guardar</h2>
<table><tr><th>Situação</th><th>Reserva recomendada</th></tr>
<tr><td>Carteira assinada, renda estável</td><td>3 a 6 meses de despesas</td></tr>
<tr><td>Autônomo, MEI ou renda variável</td><td>6 a 12 meses de despesas</td></tr></table>
<p>A conta é sobre suas <strong>despesas mensais</strong>, não sobre o salário. Se você gasta R$ 3.000 por mês e tem carteira assinada, a meta fica entre R$ 9.000 e R$ 18.000.</p>
<h2>Onde deixar</h2>
<p>A reserva precisa de três coisas: <strong>segurança</strong>, <strong>liquidez</strong> (resgate no mesmo dia) e render pelo menos perto da inflação. Opções comuns:</p>
<ul><li><strong>Tesouro Selic:</strong> título público, baixo risco, resgate rápido.</li>
<li><strong>CDB com liquidez diária</strong> que pague perto de 100% do CDI, de banco coberto pelo FGC.</li>
<li><strong>Contas remuneradas</strong> de bancos digitais com rendimento atrelado ao CDI.</li></ul>
<p>Evite ações, criptomoedas e qualquer aplicação com carência ou que possa cair de valor justo quando você precisar do dinheiro. A poupança é segura, mas costuma render menos que as opções acima.</p>
<h2>Como começar ganhando pouco</h2>
<ol><li>Defina uma primeira meta pequena: um mês de despesas.</li>
<li>Escolha um valor fixo para guardar todo mês, mesmo que seja R$ 50, e transfira assim que receber.</li>
<li>Direcione dinheiro extra (13º, restituição do IR, bicos) para a reserva até bater a meta.</li>
<li>Corte uma despesa recorrente (uma assinatura, delivery semanal) e mande esse valor direto para a reserva. Um <a href="https://projects-betanull.github.io/mei-em-dia/como-fazer-orcamento-pessoal/">orçamento por categoria</a> mostra onde cortar.</li></ol>
<h2>E se eu tiver dívidas?</h2>
<p>Se as dívidas têm juros altos (cartão rotativo, cheque especial), priorize quitá-las (veja o <a href="https://projects-betanull.github.io/mei-em-dia/como-sair-das-dividas/">plano para sair das dívidas</a>), mantendo uma reserva mínima para não voltar a usar o crédito no próximo imprevisto. Dívidas com juros baixos podem seguir no prazo enquanto a reserva cresce.</p>
<h2>Quando usar</h2>
<p>Só em emergências de verdade: perda de renda, saúde, consertos inadiáveis. Usou? A prioridade passa a ser repor a reserva.</p>
""","fin"))
A.append(("nfs-e-nacional-simples-nacional-novembro-2026-mei","NFS-e Nacional obrigatória a partir de 1º de novembro: o que muda para o MEI",
"Desde 1º de novembro de 2026, ME e EPP do Simples Nacional emitem nota de serviço pelo Emissor Nacional. Veja o que muda (e o que não muda) para o MEI.",
"""<h1>NFS-e Nacional obrigatória a partir de 1º de novembro: o que muda para o MEI</h1>
<p>A partir de <strong>1º de novembro de 2026</strong>, microempresas (ME) e empresas de pequeno porte (EPP) do Simples Nacional que prestam serviços passam a emitir a nota fiscal de serviço obrigatoriamente pelo <strong>Emissor Nacional da NFS-e</strong>, e não mais pelo sistema da prefeitura. A regra está na Resolução CGSN nº 191/2026, que adiou a data original de 1º de setembro.</p>
<h2>E o MEI? Resposta curta: para você, quase nada muda agora</h2>
<p>O MEI já é obrigado a emitir a NFS-e pelo Emissor Nacional desde <strong>setembro de 2023</strong>. Se você é MEI prestador de serviço e já emite pelo site nfse.gov.br ou pelo app NFS-e Mobile, continue do mesmo jeito.</p>
<p>A mudança de novembro vale para quem é ME ou EPP. Mas ela interessa ao MEI em duas situações:</p>
<ul><li><strong>Se você vai sair do MEI</strong> (por ter passado do <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite de faturamento</a> ou por contratar mais empregados do que o permitido): como ME no Simples Nacional, você continua emitindo pelo mesmo Emissor Nacional. Não precisa aprender o sistema da prefeitura.</li>
<li><strong>Se seus clientes são empresas do Simples:</strong> as notas que eles emitem agora seguem o mesmo padrão nacional, o que facilita conferir e guardar documentos.</li></ul>
<h2>O imposto vai para Brasília?</h2>
<p>Não. O que muda é <strong>onde a nota é emitida e o formato dela</strong>, que passa a ser igual no país inteiro. O <strong>ISS continua sendo um imposto municipal</strong>: a prefeitura segue responsável por fiscalizar, cobrar e arrecadar, e recebe automaticamente os dados das notas emitidas no ambiente nacional. Para o MEI, o ISS continua embutido no DAS mensal (R$ 5), sem mudança.</p>
<p>O padrão nacional começou a ser construído em 2021 e 2022, por acordo entre a Receita Federal e entidades de municípios, e vem sendo adotado aos poucos pelas prefeituras. Ele também é a base técnica dos novos tributos da Reforma Tributária (IBS e CBS), que começam a aparecer nas notas a partir de 2027.</p>
<h2>O que vem em 2027</h2>
<table><tr><th>Quando</th><th>O que acontece</th></tr>
<tr><td>Desde set/2023</td><td>MEI emite NFS-e só pelo Emissor Nacional</td></tr>
<tr><td>1º/11/2026</td><td>ME e EPP do Simples também passam a emitir só pelo Emissor Nacional</td></tr>
<tr><td>1º/1/2027</td><td>Empresas do Simples começam a informar IBS e CBS na NFS-e da maior parte dos serviços (<a href="https://www.gov.br/nfse/pt-br/noticias/cgnfs-e-informa-ato-conjunto-rfb-cgibs-no-7-2026-atualiza-o-cronograma-de-obrigatoriedade-de-emissao-da-nfs-e-para-ibs-e-cbs">Ato Conjunto RFB/CGIBS 7/2026</a>). O MEI é dispensado desse destaque</td></tr>
<tr><td>1º/3/2027</td><td>Prazo dos demais documentos do Simples e nova data de início da cobrança da CBS e do IBS, adiada por acordo no STF</td></tr></table>
<p>Para o MEI, o ponto de atenção em 2027 é a regra de documento fiscal da Reforma: a Resolução CGSN 190/2026 passa a exigir documento em toda venda, mas a Resolução CGSN 195/2026 permite que a DASN-SIMEI cumpra esse papel nas vendas a pessoa física. Veja os detalhes no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a> e o passo a passo de emissão no <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei/">guia de nota fiscal do MEI</a>.</p>
<h2>Checklist rápido para o MEI</h2>
<ul><li>Sua conta gov.br está no nível prata ou ouro? É ela que dá acesso ao Emissor Nacional.</li>
<li>Seus clientes e serviços frequentes estão salvos como favoritos no emissor?</li>
<li>Você registra todas as receitas, com e sem nota, no seu <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle mensal</a>? É isso que monta o relatório mensal e mostra quanto falta para o limite anual.</li></ul>
"""))
A.append(("como-sair-das-dividas","Como sair das dívidas: plano em 7 passos para quitar e limpar o nome",
"Passo a passo para sair das dívidas: listar tudo, priorizar os juros mais caros, negociar com desconto, usar o Desenrola e não voltar a se endividar.",
"""<h1>Como sair das dívidas: plano em 7 passos para quitar e limpar o nome</h1>
<p>Dívida não se resolve com força de vontade nem pagando "um pouco de cada" sem critério. Resolve-se com um plano: saber exatamente quanto deve, atacar primeiro o que cobra mais juros e negociar no momento certo. Este guia mostra o caminho em sete passos.</p>
<h2>1. Liste todas as dívidas, sem exceção</h2>
<p>Pegue as faturas, os extratos e os carnês e monte uma lista com cada dívida. Para descobrir o que você não lembra, consulte de graça:</p>
<ul><li><strong>Registrato</strong>, do Banco Central (acesso com conta gov.br): mostra empréstimos, cartões e financiamentos em seu nome em todos os bancos.</li>
<li><strong>Serasa</strong> e outros birôs de crédito: mostram as dívidas negativadas, inclusive de lojas e contas de consumo.</li></ul>
<p>Para cada dívida, anote: credor, valor total, valor da parcela, <strong>taxa de juros ao mês</strong>, quantas parcelas faltam e se está em atraso.</p>
<table><tr><th>Credor</th><th>Saldo</th><th>Juros ao mês</th><th>Situação</th></tr>
<tr><td>Cartão (rotativo)</td><td>R$ 2.400</td><td>acima de 10%</td><td>Atrasado</td></tr>
<tr><td>Cheque especial</td><td>R$ 800</td><td>até 8%</td><td>Em uso</td></tr>
<tr><td>Empréstimo pessoal</td><td>R$ 3.000</td><td>cerca de 5%</td><td>Em dia</td></tr>
<tr><td>Consignado</td><td>R$ 6.000</td><td>cerca de 1,8%</td><td>Em dia</td></tr></table>
<p class="aviso">Exemplo ilustrativo. As taxas reais variam por banco e por cliente: confira no seu contrato ou na fatura.</p>
<h2>2. Pare de criar dívida nova</h2>
<p>Não adianta quitar de um lado e abrir de outro. Enquanto estiver no plano, tire o cartão da carteira e dos apps de compra, não use o cheque especial como se fosse saldo e não faça parcelamentos novos. Quem paga conta com cartão porque o dinheiro não fecha precisa primeiro ajustar o orçamento (passo 4).</p>
<h2>3. Ordene pela taxa de juros, não pelo valor</h2>
<p>A ordem que economiza mais dinheiro é quitar primeiro a dívida com <strong>maior juro</strong>, mantendo o pagamento mínimo das outras para não gerar multa. No Brasil, as mais caras quase sempre são, nesta ordem: <strong>rotativo do cartão, cheque especial e parcelamento de fatura</strong>. Consignado e financiamento de veículo costumam ficar por último.</p>
<p>Se você precisa de motivação, existe a alternativa de quitar primeiro a menor dívida (método "bola de neve"). Custa um pouco mais em juros, mas a sensação de riscar itens da lista ajuda muita gente a não desistir. Escolha um método e siga.</p>
<h2>4. Descubra quanto sobra por mês para as dívidas</h2>
<p>Faça um orçamento realista: renda líquida menos gastos essenciais (moradia, mercado, contas, transporte, saúde). O que sobra é o valor que você pode comprometer com acordos. <strong>Nunca feche uma parcela que não cabe nesse valor</strong>: acordo quebrado volta a acumular juros e piora a negociação seguinte. Veja como montar o seu no <a href="https://projects-betanull.github.io/mei-em-dia/como-fazer-orcamento-pessoal/">guia de orçamento pessoal</a>.</p>
<h2>5. Negocie com desconto</h2>
<p>Dívidas atrasadas há mais tempo costumam ter os maiores descontos, porque o credor já espera receber pouco. Caminhos gratuitos:</p>
<ul><li><strong>Direto com o banco ou a loja</strong>, pelo app ou central de atendimento. Peça o valor para quitação à vista e compare com o parcelado.</li>
<li><strong>Plataformas de negociação</strong> como Serasa Limpa Nome, que reúnem ofertas de vários credores, principalmente nos feirões de mutirão.</li>
<li><strong>Consumidor.gov.br</strong>, serviço público para registrar reclamação e buscar acordo com empresas participantes.</li></ul>
<p>Antes de aceitar, confira o <strong>custo total</strong> (parcela × número de parcelas) e peça tudo por escrito. Pague só por boleto ou Pix com o nome do credor ou da plataforma oficial: golpistas imitam ofertas de "limpa nome".</p>
<h2>6. Use os programas do governo quando se encaixar</h2>
<p>Em 2026, o <strong>Novo Desenrola</strong> abriu renegociação para pessoas com renda de até 5 salários mínimos (R$ 8.105), com descontos de 30% a 90% em dívidas de cartão, cheque especial e crédito pessoal, juros de até 1,99% ao mês e possibilidade de usar parte do FGTS. Em setembro, uma nova medida provisória criou o <strong>Desenrola 3.0</strong>, voltado a dívidas de até R$ 10 mil atrasadas há cerca de 2 a 4 anos e meio, com desconto mínimo de 90%. Pelo cronograma do governo, os descontos dessa fase começam a chegar aos devedores a partir de <strong>fevereiro de 2027</strong>. Prazos e regras podem mudar: confira sempre em gov.br antes de decidir.</p>
<h2>7. Troque dívida cara por barata (com cuidado)</h2>
<p>Pegar um empréstimo com juros menores para quitar o rotativo ou o cheque especial pode fazer sentido, desde que a parcela caiba no orçamento e você <strong>não volte a usar</strong> o crédito que quitou. Compare sempre o Custo Efetivo Total (CET), que inclui juros, tarifas e seguros.</p>
<h2>Seus direitos como endividado</h2>
<ul><li><strong>Limite de juros do cartão:</strong> desde janeiro de 2024, os juros e encargos do rotativo e do parcelamento da fatura não podem passar de <strong>100% do valor original</strong> da dívida (Lei 14.690/2023).</li>
<li><strong>Superendividamento:</strong> quem não consegue pagar as dívidas de consumo sem comprometer o mínimo para viver pode pedir a repactuação de todas elas em um único plano, pelo Procon ou pela Justiça (Lei 14.181/2021).</li>
<li><strong>Nome limpo após o pagamento:</strong> quitada a dívida, o credor deve pedir a retirada da negativação em até 5 dias úteis.</li></ul>
<h2>Depois de quitar</h2>
<p>Redirecione o valor que ia para as parcelas para uma <a href="https://projects-betanull.github.io/mei-em-dia/reserva-de-emergencia/">reserva de emergência</a>. É ela que evita que o próximo imprevisto vire uma nova dívida no cartão.</p>
""","fin"))

A.append(("mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal","Reforma Tributária adiada para março de 2027: o que muda para o MEI no DAS e na nota fiscal",
"A cobrança da CBS e do IBS passou de 1º de janeiro para 1º de março de 2027. Veja o que isso muda para o MEI, o que continua em janeiro e o que falta definir no DAS.",
"""<h1>Reforma Tributária adiada para março de 2027: o que muda para o MEI no DAS e na nota fiscal</h1>
<p>A cobrança dos novos tributos da Reforma Tributária, que começaria em 1º de janeiro, passou para <strong>1º de março de 2027</strong>. Para o MEI, o efeito é pequeno: a parcela de CBS e IBS prevista no DAS é de só R$ 1 por mês, e as outras mudanças de janeiro, como o limite de R$ 110 mil, vêm de outra lei. Este guia mostra o que foi adiado, o que continua em janeiro e o que ainda não tem resposta oficial.</p>
<h2>O que foi adiado</h2>
<p>Em 21 de dezembro de 2026, o ministro Dias Toffoli, do STF, homologou um acordo entre o governo federal, o Comitê Gestor do IBS e confederações empresariais (ADIs 8.053 e 8.071). Segundo a <a href="https://www.gov.br/agu/pt-br/comunicacao/noticias/ministro-toffoli-homologa-acordo-e-adia-inicio-da-reforma-tributaria-1">Advocacia-Geral da União</a>, a cobrança da CBS, das novas alíquotas do IBS e do Imposto Seletivo começa em 1º de março de 2027. Até lá, continuam as regras tributárias que valiam em 31 de dezembro de 2026. A <a href="https://arq.migalhas.com.br/arquivos/2026/12/70236ffc_adi-805322.pdf">decisão</a> suspende a mudança de tributação de forma geral, sem citar o MEI nem o DAS.</p>
<p><strong>A decisão já vale, mas não é definitiva.</strong> No mesmo dia, o ministro Flávio Dino pediu que o caso fosse julgado no plenário presencial, ainda sem data marcada. Enquanto isso, o adiamento <a href="https://agenciabrasil.ebc.com.br/justica/noticia/2026-12/dino-pede-destaque-e-stf-levara-reforma-tributaria-ao-plenario-fisico">continua em vigor</a>.</p>
<h2>O que muda e o que não muda para o MEI</h2>
<table><tr><th>Tema</th><th>Situação em 23/12/2026</th></tr>
<tr><td>Parcela de CBS e IBS no DAS (R$ 1)</td><td>Estava prevista para janeiro. A decisão do STF não cita o MEI, e falta orientação sobre as guias de janeiro e fevereiro</td></tr>
<tr><td>Pagamento do DAS</td><td>Continua todo mês, sem pausa. O adiamento não suspende a guia</td></tr>
<tr><td>Aumento do DAS pelo salário mínimo</td><td>Não depende da Reforma. Vale a partir da competência de janeiro, que vence em 22 de fevereiro</td></tr>
<tr><td>Limite de R$ 110 mil e até 2 empregados</td><td>Não dependem da Reforma. Vêm da LC 238/2026, com início em 1º de janeiro</td></tr>
<tr><td>Perdão da parte do INSS do DAS</td><td>Não depende da Reforma. Também vem da LC 238/2026</td></tr>
<tr><td>Regras de documento fiscal do MEI</td><td>As resoluções preveem 1º de janeiro. Não encontramos comunicado oficial mudando essa data para o MEI</td></tr></table>
<h2>Resumo do que muda em 2027</h2>
<p>As regras do MEI estão na <strong>Resolução CGSN nº 190/2026</strong>, na <strong>Resolução CGSN nº 195/2026</strong> e no <strong>Decreto nº 13.140/2026</strong>, todos anteriores ao adiamento.</p>
<table><tr><th>Tema</th><th>Até 31/12/2026</th><th>Previsto para 2027</th></tr>
<tr><td>Impostos no DAS</td><td>INSS + ICMS (R$ 1) e/ou ISS (R$ 5)</td><td>Parcela fixa de CBS e IBS (R$ 1 no total, segundo a Resolução CGSN 190). Com a cobrança adiada para 1º/3, falta orientação sobre as guias de janeiro e fevereiro</td></tr>
<tr><td>Nota para empresa (CNPJ)</td><td>Obrigatória</td><td>Continua obrigatória</td></tr>
<tr><td>Nota para pessoa física</td><td>Só se o cliente pedir</td><td>Regra geral passa a exigir documento fiscal, mas a DASN-SIMEI poderá cumprir esse papel (Resolução CGSN 195)</td></tr>
<tr><td>Destaque de IBS e CBS na nota</td><td>Não se aplica</td><td>O MEI continua dispensado de destacar os valores</td></tr></table>
<h2>CBS e IBS: o MEI vai pagar imposto novo?</h2>
<p>A CBS (federal) substitui o PIS e a Cofins, e o IBS (de estados e municípios) vai substituir aos poucos o ICMS e o ISS, até 2033. O MEI nunca pagou PIS e Cofins, e continua sem calcular imposto sobre cada venda: tudo segue dentro do <strong>valor fixo mensal do DAS</strong>.</p>
<p>O que muda é a composição da guia. O anexo da Resolução CGSN 190/2026 com os valores fixos do MEI prevê, a partir de 2027, <strong>R$ 0,994 de CBS e R$ 0,006 de IBS</strong>, ou seja, R$ 1,00 por mês, ao lado do R$ 1 de ICMS e dos R$ 5 de ISS, que continuam. Essa previsão é anterior ao adiamento da cobrança para 1º de março, e ainda não há orientação oficial sobre como ficam as guias de janeiro e fevereiro. Nos anos seguintes, os valores de ICMS e ISS diminuem e os de IBS aumentam, acompanhando a transição.</p>
<p>Na prática, a maior mudança no valor do DAS em 2027 continua vindo do <strong>salário mínimo</strong>, que define a parte do INSS (5%). Com a projeção de R$ 1.741 do Orçamento, só o INSS passa de R$ 81,05 para R$ 87,05. O valor exato da guia de janeiro de 2027 aparecerá no Portal do Empreendedor depois do decreto do salário mínimo. Veja as contas atualizadas no guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI 2026 e 2027</a>.</p>
<h2>Nota fiscal em toda venda: o que a Resolução CGSN 190 mudou</h2>
<p>A Lei Complementar 214/2025, que regulamentou a Reforma, mudou a regra de documentos fiscais da Lei do Simples. Seguindo essa lei, a Resolução CGSN 190/2026, de agosto, retirou a antiga dispensa de nota nas vendas ao consumidor final, com efeitos a partir de 2027. Pela resolução, o MEI deve usar:</p>
<ul><li><strong>NFS-e de padrão nacional</strong> para serviços, emitida de graça no Emissor Nacional (nfse.gov.br ou app NFS-e Mobile), como o MEI já faz desde 2023. Veja o passo a passo no <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei/">guia de nota fiscal do MEI</a>.</li>
<li><strong>Nota Fiscal Fácil (NFF)</strong>, de preferência, para venda de mercadorias e alguns serviços de transporte. É o aplicativo gratuito de emissão de nota de produto; a disponibilidade depende do estado.</li></ul>
<p>A mesma resolução manteve o MEI <strong>dispensado de destacar IBS e CBS</strong> nos documentos que emite. Isso faz sentido: como o imposto é fixo no DAS, não existe valor por venda para mostrar. Se você emite nota por um sistema particular, e não pelo emissor oficial, confirme com o fornecedor que ele estará atualizado para os leiautes de 2027.</p>
<h2>DASN-SIMEI como documento fiscal: o alívio para quem vende a pessoa física</h2>
<p>Depois da Resolução 190, muitos MEIs que atendem o público (manicures, ambulantes, pequenos comércios, prestadores de serviço em domicílio) se assustaram com a ideia de emitir uma nota a cada venda de R$ 10. Em <strong>21 de outubro de 2026</strong>, o governo publicou o Decreto nº 13.140/2026 e o CGSN aprovou a Resolução nº 195/2026, que permitem usar a <strong>DASN-SIMEI como documento fiscal eletrônico</strong> nas vendas de mercadorias e serviços do MEI a <strong>consumidor final pessoa física sem CNPJ</strong>, com efeitos a partir de 1º de janeiro de 2027. O acordo homologado no STF trata da cobrança dos tributos, e não encontramos comunicado oficial que mude essa data para o MEI.</p>
<p>A Receita Federal apresentou a medida como uma simplificação das obrigações da Reforma para MEIs e nanoempreendedores. O que isso significa na prática:</p>
<ul><li><strong>Vendas a pessoa física:</strong> em vez de uma nota por venda, essas receitas poderão ser informadas na declaração anual. Se o cliente pedir a nota, você continua podendo (e devendo) emitir.</li>
<li><strong>Vendas a empresas e órgãos públicos:</strong> nada muda. A nota continua obrigatória.</li>
<li><strong>Pontos ainda em aberto:</strong> como as vendas a pessoa física serão detalhadas na DASN-SIMEI e se o formulário vai pedir informações novas ainda dependem das orientações do Comitê Gestor do Simples Nacional e do Portal do Empreendedor.</li></ul>
<p>Uma consequência é certa: se a declaração anual passa a servir de documento fiscal, ela precisa refletir exatamente o que você vendeu. Quem registra toda receita no <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a>, separando as vendas a pessoa física das vendas com nota, vai preencher a declaração sem dor de cabeça. Quem depende da memória vai ter mais trabalho e mais risco.</p>
<h2>Nanoempreendedor: quem fica sem CNPJ</h2>
<p>A Reforma criou a figura do <strong>nanoempreendedor</strong>: a pessoa física com receita bruta anual <strong>inferior à metade do limite do MEI</strong> e que não optou pelo MEI. O Decreto 13.140/2026 dispensou o nanoempreendedor de inscrição no CNPJ e de emissão de documentos fiscais eletrônicos ligados aos novos tributos. Para motoristas de aplicativo e entregadores, conta apenas 25% do valor bruto recebido por mês. As dispensas relativas ao IBS só produzem efeito a partir de 2029.</p>
<p>Isso não significa que vale a pena dar baixa no MEI para virar nanoempreendedor. O DAS é o que garante a contribuição para o INSS (aposentadoria por idade, auxílio por incapacidade, salário-maternidade), e o CNPJ permite vender para empresas e emitir nota. Antes de qualquer decisão, compare com um contador.</p>
<h2>Checklist para o MEI antes de janeiro de 2027</h2>
<ol><li><strong>Confira seu acesso gov.br</strong> (nível prata ou ouro) e entre no Emissor Nacional da NFS-e para ver se seus dados e serviços estão corretos.</li>
<li><strong>Se vende produtos</strong>, verifique se a Nota Fiscal Fácil está disponível no seu estado e faça o credenciamento na Secretaria da Fazenda, se ainda não tiver.</li>
<li><strong>Separe os clientes</strong>: quais são empresas (nota obrigatória) e quais são pessoas físicas.</li>
<li><strong>Organize o registro de vendas</strong> por tipo de cliente e por tipo de receita (comércio ou serviço), mês a mês.</li>
<li><strong>Pague em dia o DAS das competências de janeiro a junho de 2027</strong> (guias que vencem de fevereiro a julho): é a condição para manter o perdão das dívidas do INSS previsto na LC 238/2026.</li>
<li><strong>Atualize o teto</strong> do seu controle para o novo <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite de R$ 110 mil em 2027</a>.</li></ol>
<h2>O que ainda pode mudar</h2>
<p>O primeiro ponto é o próprio adiamento: o plenário do STF ainda vai julgar o acordo e pode mantê-lo ou mudá-lo. Também merecem atenção nas próximas semanas a orientação sobre as guias de janeiro e fevereiro, o formato da DASN-SIMEI com as vendas a pessoa física, o valor final do DAS de 2027 e eventuais calendários estaduais da Nota Fiscal Fácil. Este guia será atualizado quando essas orientações forem publicadas.</p>
"""))


A.append(("valor-aproximado-dos-tributos-nfs-e-mei","Valor aproximado dos tributos na NFS-e do MEI: qual opção marcar",
"MEI marca \"Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)\": é facultativo (art. 8º). Veja as outras opções e a alíquota do Simples.",
"""<h1>Valor aproximado dos tributos na NFS-e do MEI: qual opção marcar</h1>
<p>Quem emite a nota de serviço pelo Emissor Nacional encontra um campo que confunde quase todo MEI: <strong>"Valor aproximado dos tributos"</strong>. Ele traz três opções (em alguns perfis, quatro), e uma delas cita um decreto. Para o MEI, a escolha é simples: marque <strong>"Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)"</strong>. Este guia explica o motivo, mostra onde o campo aparece e como deixar a opção salva para as próximas notas.</p>
<h2>As opções do campo</h2>
<table><tr><th>Opção</th><th>O que faz</th><th>Para o MEI</th></tr>
<tr><td>Preencher os valores monetários em cada NFS-e emitida</td><td>Você digita, em reais, a estimativa de tributos federais, estaduais e municipais de cada nota</td><td>Não é necessário</td></tr>
<tr><td>Configurar os valores percentuais correspondentes</td><td>Você cadastra percentuais e o sistema calcula a estimativa em cada nota</td><td>Não é necessário</td></tr>
<tr><td><strong>Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)</strong></td><td>A nota sai sem a estimativa de tributos</td><td><strong>É a opção indicada</strong></td></tr>
<tr><td>Informar alíquota do Simples Nacional</td><td>A nota mostra só a alíquota do Simples a que a empresa está sujeita (regra facilitada do artigo 9º do decreto)</td><td>Feita para ME e EPP do Simples; o MEI não tem alíquota, paga valor fixo</td></tr></table>
<p>O campo costuma aparecer como obrigatório, mas isso só quer dizer que você precisa <strong>escolher uma das opções</strong>. Marcar "Não informar" já resolve: não é preciso digitar valor nenhum.</p>
<h2>Por que o MEI pode não informar</h2>
<p>O campo existe por causa da <strong>Lei 12.741/2012</strong>, conhecida como Lei da Transparência Fiscal, que manda mostrar ao consumidor quanto do preço corresponde, aproximadamente, a impostos. O <strong>Decreto 8.264/2014</strong> regulamentou essa lei e, no <strong>artigo 8º</strong>, tornou a regra <strong>facultativa para o MEI</strong>. Por isso o emissor oferece uma opção que cita justamente esse decreto.</p>
<p>Faz sentido: o MEI não calcula imposto sobre cada venda. Tudo o que ele paga está no valor fixo mensal do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>, que é o mesmo emitindo uma nota ou cem. Não existe um percentual de imposto "embutido" em cada serviço para mostrar ao cliente.</p>
<h2>Onde o campo aparece no Emissor Nacional</h2>
<ul><li><strong>Na emissão completa da nota:</strong> na etapa de valores, depois do valor do serviço e da tributação municipal, no fim da tela.</li>
<li><strong>Nas configurações:</strong> no ícone de engrenagem, no canto superior da tela inicial, abaixo das informações de contato. Marcando a opção ali, ela já vem escolhida nas notas seguintes.</li></ul>
<p>Vale configurar uma vez, no primeiro acesso. A posição dos campos pode mudar quando o emissor é atualizado, mas o nome do campo e o texto da opção são esses.</p>
<h2>Passo a passo</h2>
<ol><li>Entre em nfse.gov.br com sua conta gov.br (nível prata ou ouro).</li>
<li>Abra as configurações (engrenagem) e localize "Valor aproximado dos tributos".</li>
<li>Marque "Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)" e salve.</li>
<li>Ao emitir uma nota, confira na etapa de valores se a opção continua marcada.</li></ol>
<p>O restante da emissão está no guia <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei/">nota fiscal MEI: quando é obrigatória e como emitir</a>.</p>
<h2>Marquei outra opção. A nota está errada?</h2>
<p>Não. Informar a estimativa é opcional para o MEI, não proibido. Esse campo é apenas informativo para o cliente: ele <strong>não cria imposto a pagar</strong> nem muda o valor do seu DAS. Nas próximas notas, basta escolher a opção de não informar.</p>
<h2>E se o cliente pedir o valor dos tributos na nota?</h2>
<p>Algumas empresas pedem a nota "com os tributos" por hábito, porque recebem assim de fornecedores maiores. Você pode explicar que, como MEI, paga os impostos em valor fixo pelo DAS e que o Decreto 8.264/2014 torna essa informação facultativa. Se mesmo assim o cliente exigir, as duas primeiras opções do campo permitem informar uma estimativa; nesse caso, vale pedir a um contador o percentual adequado à sua atividade.</p>
<h2>Isso tem a ver com IBS e CBS em 2027?</h2>
<p>São regras diferentes. O "valor aproximado dos tributos" vem da Lei da Transparência Fiscal, de 2012. Já o IBS e a CBS são os tributos novos da Reforma Tributária, e para eles a Resolução CGSN 190/2026 mantém o MEI <strong>dispensado de destacar os valores</strong> na nota. Veja o que muda no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a>.</p>
<h2>Outros cuidados ao emitir a NFS-e</h2>
<ul><li>Escolha o código de serviço que corresponde à atividade registrada no seu CNPJ.</li>
<li>Salve como favoritos os clientes e serviços que se repetem.</li>
<li>Lance o valor de cada nota no seu <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a>: ele entra no <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal</a> e conta para o limite anual.</li></ul>
"""))
A.append(("mei-2027-o-que-muda","MEI 2027: o que muda no limite, no DAS, na nota fiscal e nos prazos",
"Limite de R$ 110 mil, até 2 empregados, DAS com novo salário mínimo, CBS e IBS, nota fiscal, perdão de dívidas e o calendário do MEI em 2027, em um só lugar.",
"""<h1>MEI 2027: o que muda no limite, no DAS, na nota fiscal e nos prazos</h1>
<p>2027 é o ano com mais mudanças para o MEI desde 2018. A Lei Complementar 238/2026 aumentou o limite de faturamento e o número de empregados, e a Reforma Tributária começa a chegar ao Simples Nacional, com a cobrança dos novos tributos adiada para 1º de março. Esta página resume tudo o que muda, com o link para o guia completo de cada assunto.</p>
<h2>Resumo: MEI em 2026 e em 2027</h2>
<table><tr><th>Tema</th><th>2026</th><th>2027</th></tr>
<tr><td>Limite de faturamento</td><td>R$ 81.000</td><td><strong>R$ 110.000</strong></td></tr>
<tr><td>Média por mês</td><td>R$ 6.750</td><td>R$ 9.166,67</td></tr>
<tr><td>Empregados</td><td>1</td><td><strong>Até 2</strong></td></tr>
<tr><td>DAS (comércio / serviços / os dois)</td><td>R$ 82,05 / 86,05 / 87,05</td><td>Previsão de R$ 88,05 / 92,05 / 93,05, mais R$ 1 de CBS e IBS (cobrança geral adiada para março)</td></tr>
<tr><td>Nota para pessoa física</td><td>Só se o cliente pedir</td><td>Documento fiscal em toda venda, mas a DASN-SIMEI poderá cumprir esse papel</td></tr>
<tr><td>Dívidas antigas do DAS</td><td>Cobradas normalmente</td><td>Parte do INSS vencida até 13/10/2026 é perdoada</td></tr></table>
<h2>Limite de faturamento: R$ 110 mil</h2>
<p>O teto anual sobe de R$ 81 mil para <strong>R$ 110 mil em 2027</strong> e para R$ 140 mil a partir de 2028. A tolerância de 20% continua: quem faturar até R$ 132 mil em 2027 paga DAS complementar sobre o excesso e vira Microempresa em janeiro seguinte. O novo valor não vale para 2026. A lei condiciona a ampliação às leis orçamentárias, então vale acompanhar as orientações oficiais no começo do ano. Detalhes, limite proporcional e exemplos no guia do <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite do MEI em 2027</a>.</p>
<h2>Até 2 empregados</h2>
<p>A partir de 1º de janeiro de 2027, o MEI pode ter <strong>dois empregados</strong> com carteira assinada, cada um recebendo o salário mínimo ou o piso da categoria. Os encargos continuam sendo 3% de INSS patronal e 8% de FGTS. Veja quanto custa no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-pode-ter-funcionario/">MEI pode ter funcionário?</a>.</p>
<h2>DAS: valor novo a partir da guia de janeiro</h2>
<p>A parte do INSS é de 5% do salário mínimo. Com a projeção de R$ 1.741 da proposta de Orçamento, o DAS ficaria entre R$ 88,05 e R$ 93,05, conforme a atividade. O valor oficial depende do decreto do salário mínimo, que sai no fim de dezembro. A regulamentação da Reforma prevê ainda uma parcela fixa de R$ 1 de CBS e IBS; como a cobrança desses tributos foi adiada para 1º de março, falta orientação oficial sobre as guias de janeiro e fevereiro. A primeira guia com o valor novo vence em <strong>22 de fevereiro de 2027</strong>. Contas completas no guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI 2026 e 2027</a>.</p>
<h2>Perdão das dívidas do DAS</h2>
<p>A LC 238/2026 perdoou a <strong>parte do INSS do DAS vencida até 13 de outubro de 2026</strong>. O cancelamento é automático, a partir de 1º de janeiro de 2027, sem pedido. ICMS e ISS não entram. Para manter o perdão, quem continua MEI precisa pagar em dia o DAS das competências de janeiro a junho de 2027, com vencimentos de fevereiro a julho. Veja as condições no <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">guia do DAS</a>.</p>
<h2>Nota fiscal e Reforma Tributária</h2>
<p>A cobrança da CBS e do IBS passou de 1º de janeiro para <strong>1º de março de 2027</strong>, por acordo homologado no STF em 21 de dezembro. A decisão vale desde já, mas ainda será julgada pelo plenário. O acordo não trata do limite de R$ 110 mil nem dos 2 empregados, que vêm da LC 238/2026.</p>
<p>Pela Resolução CGSN 190/2026, a regra geral passa a exigir documento fiscal em toda venda a partir de 2027. Para aliviar quem vende a pessoa física, a Resolução CGSN 195/2026 e o Decreto 13.140/2026 permitem que a <strong>DASN-SIMEI sirva de documento fiscal</strong> nessas vendas. Para empresas e órgãos públicos, a nota continua obrigatória, e o MEI segue dispensado de destacar IBS e CBS. Entenda no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a> e veja como emitir no guia de <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei/">nota fiscal do MEI</a>.</p>
<h2>Calendário do MEI em 2027</h2>
<table><tr><th>Data</th><th>O que acontece</th></tr>
<tr><td>Fim de dezembro de 2026</td><td>Decreto do salário mínimo define o valor do DAS de 2027</td></tr>
<tr><td>1º de janeiro</td><td>Passam a valer o limite de R$ 110 mil, os 2 empregados, o perdão de dívidas e as regras de documento fiscal do MEI</td></tr>
<tr><td>A partir de janeiro</td><td>Já é possível enviar a DASN-SIMEI referente a 2026</td></tr>
<tr><td>22 de fevereiro</td><td>Vence o primeiro DAS com o valor novo (competência de janeiro)</td></tr>
<tr><td>Todo dia 20</td><td>DAS do mês anterior e <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal de receitas</a></td></tr>
<tr><td>1º de março</td><td>Nova data de início da cobrança da CBS e do IBS (o plenário do STF ainda vai julgar o adiamento)</td></tr>
<tr><td>31 de maio</td><td>Fim do prazo da <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">DASN-SIMEI</a> referente a 2026</td></tr>
<tr><td>Março a maio (datas a confirmar)</td><td>Declaração do <a href="https://projects-betanull.github.io/mei-em-dia/imposto-de-renda-mei-parcela-isenta-2027/">Imposto de Renda 2027</a> da pessoa física, com a parcela isenta do lucro do MEI</td></tr>
<tr><td>Fevereiro a julho</td><td>Vencem os DAS das competências de janeiro a junho, que precisam ser pagos em dia para manter o perdão</td></tr></table>
<h2>O que fazer ainda em 2026</h2>
<ol><li><strong>Confira o faturamento do ano.</strong> Em 2026 o limite ainda é R$ 81 mil; planeje novembro e dezembro se estiver perto.</li>
<li><strong>Não contrate o segundo empregado antes de janeiro.</strong> Em 2026 isso ainda tira a empresa do MEI.</li>
<li><strong>Consulte suas pendências</strong> na Receita Federal e no Regularize para saber o que entra no perdão (só o que venceu até 13/10/2026).</li>
<li><strong>Pague o DAS de outubro até 23 de novembro</strong> (o dia 20 é feriado nacional) e o de novembro até 21 de dezembro (o dia 20 cai num domingo). Guias vencidas depois de 13/10/2026 não entram no perdão.</li>
<li><strong>Teste seu acesso</strong> ao Emissor Nacional da NFS-e com a conta gov.br prata ou ouro.</li>
<li><strong>Atualize seu <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a></strong> para o teto de R$ 110 mil em janeiro.</li></ol>
"""))

A.append(("imposto-de-renda-mei-parcela-isenta-2027","Quanto do lucro do MEI é isento no Imposto de Renda 2027: como calcular a parcela isenta",
"Como calcular a parcela isenta do lucro do MEI (8%, 16% ou 32% da receita), a parte tributável e quando o MEI precisa declarar o IRPF 2027, com exemplos e a nova faixa de isenção.",
"""<h1>Quanto do lucro do MEI é isento no Imposto de Renda 2027: como calcular a parcela isenta</h1>
<p>O MEI não paga Imposto de Renda pela empresa: o DAS mensal já cobre os tributos do CNPJ. Mas o dinheiro que sobra e vai para o seu bolso é renda da pessoa física, e só uma parte dele é isenta. Este guia mostra como calcular essa parte, chamada de <strong>parcela isenta</strong>, quanto fica tributável e quando você precisa entregar a declaração do IRPF em 2027, que se refere ao que você ganhou em 2026.</p>
<h2>Por que o assunto voltou: o MEI e os "penduricalhos"</h2>
<p>A nova lei do Imposto de Renda (Lei 15.270/2025) zerou o imposto de quem ganha até R$ 5 mil por mês desde janeiro de 2026 e criou um imposto mínimo para quem recebe mais de R$ 600 mil por ano. Junto com ela, ganhou força a comparação entre o pequeno empreendedor e as verbas extras de juízes e promotores, os chamados "penduricalhos": pagamentos como auxílio-moradia são classificados como indenização e, por isso, não pagam Imposto de Renda, como mostrou a <a href="https://www.gazetadopovo.com.br/economia/nova-lei-do-imposto-de-renda-poupara-penduricalhos-que-duplicam-salarios-de-juizes/" rel="nofollow">Gazeta do Povo</a>. Já o MEI tem isenção só até um limite, e o lucro que passa dele entra na tabela do IR como um salário.</p>
<p>A boa notícia é que, para a maioria dos MEIs, a conta termina em imposto zero: a parcela isenta somada à nova faixa de isenção cobre quase todo o lucro de quem fatura dentro do limite. Mas, para saber se você precisa declarar e como preencher, é preciso fazer o cálculo.</p>
<h2>O que é a parcela isenta</h2>
<p>A Lei Complementar 123/2006 (artigo 14) torna isentos de IR os lucros que a empresa do Simples Nacional, incluindo o MEI, paga ao dono, exceto o que for pró-labore, aluguel ou pagamento por serviços. Sem contabilidade completa, essa isenção tem um teto: um percentual da receita bruta do ano, o mesmo usado no Lucro Presumido (artigo 15 da Lei 9.249/1995).</p>
<table><tr><th>Atividade do MEI</th><th>Percentual isento sobre a receita bruta</th></tr>
<tr><td>Comércio e indústria</td><td><strong>8%</strong></td></tr>
<tr><td>Transporte de cargas</td><td><strong>8%</strong></td></tr>
<tr><td>Transporte de passageiros</td><td><strong>16%</strong></td></tr>
<tr><td>Serviços em geral</td><td><strong>32%</strong></td></tr></table>
<p>Se você vende produtos e também presta serviços, aplique cada percentual à receita da sua atividade e some os resultados. Os valores separados por tipo são os mesmos que você informa na <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">DASN-SIMEI</a>.</p>
<h2>Como calcular, passo a passo</h2>
<ol><li><strong>Receita bruta de 2026:</strong> tudo o que entrou no CNPJ no ano, separado em comércio/indústria e serviços.</li>
<li><strong>Despesas de 2026:</strong> tudo o que a empresa pagou e você consegue comprovar com nota, recibo ou extrato (mercadorias, material, aluguel do ponto, DAS, internet, combustível de trabalho).</li>
<li><strong>Lucro apurado</strong> = receita bruta − despesas.</li>
<li><strong>Parcela isenta</strong> = receita bruta × percentual da atividade. Se o lucro for menor do que isso, a parcela isenta é o próprio lucro.</li>
<li><strong>Parcela tributável</strong> = lucro apurado − parcela isenta. Se der zero ou negativo, não há parte tributável.</li></ol>
<p>Repare que as despesas não aumentam a isenção: elas só diminuem o lucro. Por isso, quem tem poucas despesas e fatura bem costuma ter parte tributável, e quem revende mercadoria com margem pequena costuma ter pouca.</p>
<h2>Exemplos</h2>
<table><tr><th></th><th>Ana (serviços)</th><th>Bruno (comércio)</th><th>Carla (comércio e serviços)</th></tr>
<tr><td>Receita bruta</td><td>R$ 60.000</td><td>R$ 80.000</td><td>R$ 40.000 + R$ 30.000</td></tr>
<tr><td>Despesas</td><td>R$ 12.000</td><td>R$ 52.000</td><td>R$ 28.000</td></tr>
<tr><td>Lucro apurado</td><td>R$ 48.000</td><td>R$ 28.000</td><td>R$ 42.000</td></tr>
<tr><td>Parcela isenta</td><td>32% de 60.000 = <strong>R$ 19.200</strong></td><td>8% de 80.000 = <strong>R$ 6.400</strong></td><td>8% de 40.000 + 32% de 30.000 = <strong>R$ 12.800</strong></td></tr>
<tr><td>Parcela tributável</td><td><strong>R$ 28.800</strong></td><td><strong>R$ 21.600</strong></td><td><strong>R$ 29.200</strong></td></tr></table>
<p>Outro caso: Diego presta serviços, faturou R$ 50.000 e teve R$ 40.000 de despesas. O lucro de R$ 10.000 é menor que 32% da receita (R$ 16.000), então todo o lucro é isento e não há parte tributável.</p>
<h2>E com contabilidade completa?</h2>
<p>O teto de 8%, 16% ou 32% não se aplica se a empresa mantiver escrituração contábil (livro diário, balanço) que mostre um lucro maior. Nesse caso, todo o lucro comprovado pode ser isento. Para o MEI, isso exige um contador e um custo mensal; só costuma valer a pena para quem fatura perto do limite e tem pouca despesa. Um controle em planilha ajuda a calcular e comprovar o lucro, mas não é escrituração contábil.</p>
<h2>A parte tributável paga imposto?</h2>
<p>A parcela tributável é somada aos seus outros rendimentos tributáveis do ano, como salário de um emprego com carteira, aluguel ou aposentadoria, e o total passa pela tabela progressiva. Com a Lei 15.270/2025, na declaração de 2027 (ano de 2026):</p>
<ul><li>até <strong>R$ 60.000</strong> de rendimentos tributáveis no ano, o imposto é <strong>zerado</strong>;</li>
<li>de R$ 60.000,01 a <strong>R$ 88.200</strong>, há um desconto que diminui conforme a renda sobe;</li>
<li>acima de R$ 88.200, vale a tabela normal.</li></ul>
<p>Nos exemplos acima, Ana, Bruno e Carla, se não tiverem outra renda tributável, ficam abaixo de R$ 60 mil e não pagam nada. Um MEI de serviços que faturou o limite de 2026 (R$ 81 mil) com R$ 6 mil de despesas teria R$ 75.000 de lucro, R$ 25.920 isentos e R$ 49.080 tributáveis: também imposto zero. Quem tem salário além do MEI precisa somar tudo antes de concluir.</p>
<h2>Quando o MEI precisa declarar o IRPF 2027</h2>
<p>Ser MEI, sozinho, não obriga a declarar. A Receita Federal divulga as regras do IRPF 2027 no começo do ano. Como referência, na declaração de 2026 era obrigado quem, entre outros casos:</p>
<ul><li>recebeu mais de <strong>R$ 35.584</strong> em rendimentos tributáveis (aqui entra a parcela tributável do MEI, somada a salário e outras rendas);</li>
<li>recebeu mais de <strong>R$ 200 mil</strong> em rendimentos isentos, como a parcela isenta do MEI;</li>
<li>tinha bens acima de <strong>R$ 800 mil</strong> em 31 de dezembro;</li>
<li>vendeu ações acima de R$ 40 mil no ano ou teve ganho de capital.</li></ul>
<p>O que conta é a parte tributável, não o faturamento. Ana, com R$ 28.800 tributáveis e sem outra renda, não seria obrigada pelo critério da renda. O MEI do exemplo de R$ 81 mil, com R$ 49.080 tributáveis, seria obrigado a declarar, mesmo sem imposto a pagar. Se os limites de 2027 mudarem, esta página será atualizada.</p>
<h2>Como informar na declaração</h2>
<ul><li><strong>Parcela isenta:</strong> ficha "Rendimentos Isentos e Não Tributáveis", item "Rendimento de sócio ou titular de microempresa ou empresa de pequeno porte optante pelo Simples Nacional, exceto pró-labore", com o CNPJ do MEI.</li>
<li><strong>Parcela tributável:</strong> ficha "Rendimentos Tributáveis Recebidos de Pessoa Jurídica", com o CNPJ do MEI como fonte pagadora e imposto retido igual a zero.</li></ul>
<p>Não confunda com a DASN-SIMEI: ela é a declaração da empresa, entregue até 31 de maio, e informa só o faturamento. O IRPF é a declaração da pessoa física e tem prazo próprio (em 2026, foi até 29 de maio).</p>
<h2>E as dívidas do DAS?</h2>
<p>O perdão da parte do INSS do DAS vencida até 13 de outubro de 2026 (LC 238/2026) não muda o cálculo do Imposto de Renda: ele mexe só nas dívidas da empresa. Datas, condições e o que fica de fora estão no guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI 2026 e 2027</a>.</p>
<h2>O que separar desde já</h2>
<ol><li>Some a receita de 2026 por tipo (comércio/indústria e serviços), mês a mês, a partir dos seus <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatórios mensais</a>.</li>
<li>Junte os comprovantes das despesas do ano: são eles que provam o lucro.</li>
<li>Calcule lucro, parcela isenta e parcela tributável com a fórmula acima.</li>
<li>Some os outros rendimentos da pessoa física e confira os critérios de obrigatoriedade quando a Receita divulgar as regras de 2027.</li>
<li>Para 2027, mantenha o <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a> em dia e o dinheiro da empresa <a href="https://projects-betanull.github.io/mei-em-dia/separar-dinheiro-pessoal-e-da-empresa-mei/">separado do pessoal</a>: a conta do ano seguinte fica pronta sozinha.</li></ol>
"""))

A.append(("tributacao-do-issqn-nfs-e-mei","Tributação do ISSQN na NFS-e do MEI: o que marcar e por que o campo vem travado",
"Aviso \"não podem ser alteradas pois o tributo (ISSQN) será apurado pelo Simples Nacional\" é normal no MEI. Veja o que é \"exceto retenção\" e o que marcar.",
"""<h1>Tributação do ISSQN na NFS-e do MEI: o que marcar e por que o campo vem travado</h1>
<p>Na etapa <strong>Valores</strong> do Emissor Nacional da NFS-e aparece o bloco <strong>"Tributação Municipal"</strong>, com a pergunta sobre a <strong>"Tributação do ISSQN sobre o serviço prestado"</strong>. Muitos MEIs travam aqui: o campo vem marcado, não deixa mudar e mostra um aviso dizendo que as informações <strong>"não podem ser alteradas"</strong>. Isso é normal. Este guia explica o que cada opção significa, por que o sistema decide sozinho para o MEI e o que fazer quando o cliente fala em ISS retido.</p>
<h2>Resposta curta</h2>
<p>Se você é MEI e prestou um serviço para um cliente no Brasil, a situação é <strong>"Operação tributável"</strong>. O ISS do MEI já está pago no <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>, em valor fixo de <strong>R$ 5 por mês</strong> para quem presta serviço, por isso a nota não calcula ISS nenhum. Você não precisa preencher alíquota, base de cálculo nem valor do imposto.</p>
<h2>O aviso "As informações de Tributação Municipal abaixo não podem ser alteradas"</h2>
<p>Quando o emissor reconhece que o CNPJ é de um MEI, ele preenche o bloco de tributação municipal sozinho e mostra um aviso. Na versão atual, o texto é: <em>"As informações de tributação municipal abaixo, exceto retenção, não podem ser alteradas pois o tributo (ISSQN) será apurado pelo Simples Nacional. Para alguns serviços, dedução/redução pode ser alterada. Confira as regras do sistema."</em> Versões anteriores mostravam só a primeira frase, sem o "exceto retenção". A ideia é a mesma:</p>
<ul><li>o ISS do MEI não é calculado nota a nota;</li>
<li>ele é cobrado no DAS mensal, junto com o INSS (e o ICMS, se houver comércio ou indústria);</li>
<li>por isso o sistema trava os campos e não deixa você informar alíquota ou valor.</li></ul>
<p>Não é erro de cadastro nem bloqueio do seu CNPJ. Siga para a próxima etapa.</p>
<h3>O que significam "exceto retenção" e "dedução/redução pode ser alterada"</h3>
<ul><li><strong>"Exceto retenção":</strong> a única pergunta do bloco que continua aberta é a da retenção do ISSQN. Para o MEI, a resposta é sem retenção, como explicado mais abaixo.</li>
<li><strong>"Para alguns serviços, dedução/redução pode ser alterada":</strong> algumas atividades, como certos serviços de construção, admitem deduzir materiais da base de cálculo nas regras do município. Para a grande maioria dos MEIs, não há nada a preencher: deixe sem dedução e sem redução.</li>
<li><strong>"Confira as regras do sistema":</strong> é um lembrete genérico para casos especiais. Se o seu serviço é comum e o cliente está no Brasil, siga em frente.</li></ul>
<h2>As 4 opções de tributação do ISSQN</h2>
<p>O campo existe para todas as empresas, não só para o MEI. Pelo manual da NFS-e Nacional, as opções são:</p>
<table><tr><th>Opção</th><th>Quando se usa</th><th>Para o MEI</th></tr>
<tr><td><strong>Operação tributável</strong></td><td>Serviço comum, prestado no Brasil, sobre o qual o ISS incide normalmente</td><td><strong>É o caso de quase todo MEI</strong></td></tr>
<tr><td>Imunidade</td><td>Casos em que a Constituição proíbe cobrar o imposto (por exemplo, certos serviços de entidades e templos)</td><td>Raríssimo</td></tr>
<tr><td>Exportação de serviço</td><td>Serviço prestado para cliente no exterior, com resultado lá fora</td><td>Só se o cliente for de fora do país</td></tr>
<tr><td>Não incidência</td><td>Atividade que não é serviço tributado pelo ISS</td><td>Não se aplica a quem emite nota de serviço do próprio CNPJ</td></tr></table>
<p>Na prática, o MEI quase nunca escolhe: o emissor já deixa marcada a situação compatível com o regime do MEI. Se você tem uma situação especial (cliente no exterior, por exemplo) e o emissor não aceitar a opção, procure a prefeitura ou um contador antes de emitir.</p>
<h2>"Há retenção do ISSQN pelo Tomador/Adquirente ou pelo Intermediário?"</h2>
<p>Essa é outra pergunta da etapa Valores. <strong>Retenção</strong> é quando o cliente desconta o ISS do pagamento e recolhe o imposto no seu lugar. Para o MEI, isso não faz sentido: o ISS já está no DAS, em valor fixo, e o MEI não tem alíquota de ISS sobre a nota. Por isso, a resposta do MEI é que <strong>não há retenção</strong> (ISSQN não retido), e o sistema nacional não aceita nota de MEI com ISS retido.</p>
<p>Se uma empresa cliente quiser reter ISS do seu pagamento por costume, explique que você é MEI e recolhe o ISS em valor fixo pelo DAS. Se o desconto já foi feito, peça a devolução ao cliente; se ele insistir, vale consultar a prefeitura do município dele.</p>
<h2>Outros campos do bloco de tributação</h2>
<ul><li><strong>Benefício municipal</strong> ("Este serviço prestado está amparado por algum benefício municipal?"): o normal para o MEI é não.</li>
<li><strong>Regime especial de tributação:</strong> é para casos como cooperativas e sociedades de profissionais. Para o MEI, "Nenhum".</li>
<li><strong>Valor aproximado dos tributos:</strong> logo abaixo, marque "Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)". O motivo está no guia <a href="https://projects-betanull.github.io/mei-em-dia/valor-aproximado-dos-tributos-nfs-e-mei/">valor aproximado dos tributos na NFS-e do MEI</a>.</li></ul>
<h2>Passo a passo da etapa Valores para o MEI</h2>
<ol><li>Informe o <strong>valor do serviço prestado</strong> (o total cobrado do cliente).</li>
<li>Se houver desconto já combinado, use o campo de desconto incondicionado; se não, deixe zerado.</li>
<li>No bloco "Tributação Municipal", confira o aviso e siga sem mudar nada.</li>
<li>Na pergunta de retenção, deixe sem retenção.</li>
<li>Em "Valor aproximado dos tributos", escolha a opção do Decreto 8.264/2014.</li>
<li>Avance, confira a prévia e emita.</li></ol>
<p>As etapas anteriores (cliente, código do serviço e descrição) estão no guia <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei/">nota fiscal MEI: quando é obrigatória e como emitir</a>.</p>
<h2>E em 2027, com IBS e CBS?</h2>
<p>A Reforma Tributária cria o IBS e a CBS, mas o MEI continua pagando tudo no DAS e segue dispensado de destacar esses valores na nota. O ISS do MEI também continua no DAS. Veja os detalhes em <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a>.</p>
<h2>Depois de emitir</h2>
<p>Lance o valor da nota no seu <a href="https://projects-betanull.github.io/mei-em-dia/controle-financeiro-mei/">controle financeiro</a>. Ele entra no <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal de receitas brutas</a> e conta para o limite do ano: R$ 81 mil em 2026 e R$ 110 mil em 2027.</p>
"""))

A.append(("cancelar-nfs-e-mei-emissor-nacional","Como cancelar NFS-e do MEI no Emissor Nacional (ou substituir a nota errada)",
"Para cancelar NFS-e do MEI: notas emitidas, 3 pontinhos, cancelar ou substituir. Veja o prazo da sua cidade e o que fazer com \"Solicitar Análise Fiscal\".",
"""<h1>Como cancelar NFS-e do MEI no Emissor Nacional (ou substituir a nota errada)</h1>
<p>Errou o valor, o cliente ou a descrição da nota fiscal de serviço? No Emissor Nacional da NFS-e, que todo MEI usa para notas de serviço desde setembro de 2023, uma nota emitida não pode ser editada. Existem dois caminhos: <strong>cancelar</strong> a nota ou <strong>substituir</strong> por uma nova. Este guia mostra onde ficam as opções, qual escolher, o que significa a opção <strong>"Solicitar Análise Fiscal"</strong> e o que muda no seu controle de MEI depois.</p>
<h2>Resposta curta</h2>
<p>Entre no Emissor Nacional, abra a lista de <strong>notas emitidas</strong>, clique nos <strong>três pontinhos</strong> à direita da nota e escolha <strong>cancelar</strong> ou <strong>substituir</strong>. Se a nota ainda estiver dentro das regras do seu município, o cancelamento sai na hora, com motivo e justificativa. Se não estiver, o sistema troca o botão por <strong>"Solicitar Análise Fiscal"</strong>, e quem decide é a prefeitura.</p>
<h2>Cancelar ou substituir: qual escolher</h2>
<table><tr><th>Situação</th><th>O que fazer</th></tr>
<tr><td>O serviço não foi prestado ou a venda foi desfeita</td><td><strong>Cancelar</strong></td></tr>
<tr><td>Nota emitida em duplicidade</td><td><strong>Cancelar</strong> a repetida</td></tr>
<tr><td>Serviço prestado, mas com erro na descrição, no código do serviço ou em outro dado da nota</td><td><strong>Substituir</strong></td></tr>
<tr><td>Nota emitida para o cliente errado</td><td>Substituir, se o seu município permitir trocar o tomador; se não, cancelar e emitir outra</td></tr></table>
<p>A regra prática é simples: se o serviço aconteceu, a nota precisa continuar existindo de alguma forma, e o caminho é substituir. Algumas prefeituras recusam o cancelamento justamente quando há prova de que o serviço foi prestado e o caso pedia substituição.</p>
<h2>Passo a passo para cancelar a NFS-e</h2>
<ol><li>Acesse o Emissor Nacional (nfse.gov.br, opção do emissor web) com o login gov.br ou o certificado digital.</li>
<li>Abra a consulta de <strong>notas emitidas</strong> e localize a nota pelo número, pela data ou pelo cliente.</li>
<li>Clique nos <strong>três pontinhos</strong> na linha da nota e escolha a opção de cancelamento.</li>
<li>Escolha o <strong>motivo</strong>. O sistema nacional trabalha com três: erro na emissão, serviço não prestado e outros.</li>
<li>Escreva a <strong>justificativa</strong>, que é obrigatória. Seja objetivo, por exemplo: "Nota emitida em duplicidade; a nota correta é a de número 15".</li>
<li>Confirme. A nota passa a aparecer como cancelada, e o cliente consegue ver a situação ao consultar a chave de acesso.</li></ol>
<p>Avise o cliente por mensagem ou e-mail. Se ele já tinha lançado a nota na contabilidade dele, precisa saber que ela não vale mais.</p>
<h2>Qual é o prazo para cancelar</h2>
<p>Aqui está a dúvida que mais gera confusão: <strong>o prazo não é igual no Brasil inteiro</strong>. O Sistema Nacional permite cancelamento automático por até 730 dias (cerca de 2 anos) da emissão, mas cada município configura as próprias regras dentro desse teto. Alguns exemplos de 2026:</p>
<ul><li><strong>Belo Horizonte:</strong> cancelamento automático para notas emitidas há no máximo 730 dias, desde que a prefeitura não tenha bloqueado a nota.</li>
<li><strong>Várzea Grande (MT):</strong> o pedido precisa ser feito até o quinto dia do mês seguinte ao da emissão, e o cancelamento sem análise vale só para notas de até R$ 5 mil emitidas há até 5 dias.</li></ul>
<p>Por isso, o melhor é cancelar <strong>assim que perceber o erro</strong>. Se quiser saber a regra exata da sua cidade, procure "NFS-e Nacional cancelamento" no site da prefeitura ou pergunte no setor de ISS.</p>
<h2>O que é "Solicitar Análise Fiscal"</h2>
<p>Quando a nota não cumpre as condições do cancelamento automático (prazo vencido, valor acima do limite da cidade ou outra regra local), o emissor não mostra mais o botão de cancelar. No lugar dele aparece <strong>"Solicitar Análise Fiscal"</strong>. Você informa o motivo e a justificativa, e o pedido vai para a prefeitura.</p>
<ul><li>A prefeitura pode <strong>deferir</strong> (a nota é cancelada) ou <strong>indeferir</strong> (a nota continua valendo).</li>
<li>Ela pode pedir documentos, como a conversa com o cliente ou o comprovante de que o serviço não aconteceu.</li>
<li>Enquanto o pedido estiver em análise, a nota não pode ser substituída.</li>
<li>Depois de um indeferimento, o sistema não aceita novo pedido de cancelamento nem a substituição daquela nota pelo emissor.</li></ul>
<p>Justificativa bem escrita faz diferença. Explique o que aconteceu, com data, e diga qual nota ficou valendo, se houver outra.</p>
<h2>Como substituir uma NFS-e</h2>
<p>A substituição emite uma nota nova que <strong>cancela a anterior automaticamente</strong>, e as duas ficam ligadas no sistema. Pela mesma lista de notas emitidas, use os três pontinhos e escolha substituir. O emissor abre a nota preenchida para você corrigir e pede o motivo, que na maioria dos casos do MEI é "outros", com uma explicação curta.</p>
<p>Alguns cuidados:</p>
<ul><li><strong>A competência (mês da nota) não muda</strong> na substituição.</li>
<li>Para empresas do Simples Nacional, incluindo o MEI, o leiaute nacional costuma travar a troca do tomador identificado e do valor do serviço; se for isso que está errado, o caminho pode ser cancelar e emitir outra nota. Algumas prefeituras liberam a troca do tomador.</li>
<li>O prazo da substituição também é definido pelo município. Há cidades com até 2 anos e cidades com apenas 2 dias.</li></ul>
<p>Se precisar emitir a nota correta do zero, o passo a passo está no guia <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei/">nota fiscal MEI: quando é obrigatória e como emitir</a>.</p>
<h2>Quando não dá mais para cancelar</h2>
<ul><li><strong>O cliente já confirmou a nota</strong> no sistema: a partir daí não cabe cancelamento, análise fiscal nem substituição pelo emissor. Só a prefeitura pode cancelar.</li>
<li><strong>O cliente rejeitou a nota:</strong> a rejeição sozinha não cancela nada. Você ainda precisa cancelar ou substituir dentro do prazo.</li>
<li><strong>A prefeitura bloqueou a nota:</strong> nenhuma das opções fica disponível; procure o setor de ISS.</li></ul>
<h2>E o DAS, o ISS e o relatório mensal?</h2>
<p>Para o MEI, cancelar uma nota não gera imposto a devolver. O ISS do MEI não é calculado nota a nota: ele já está no <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS mensal</a>, em valor fixo. É por isso que a nota do MEI sai com o bloco de tributação travado, como explica o guia <a href="https://projects-betanull.github.io/mei-em-dia/tributacao-do-issqn-nfs-e-mei/">tributação do ISSQN na NFS-e do MEI</a>. O DAS do mês continua igual, com ou sem a nota.</p>
<p>O que muda é o seu controle:</p>
<ul><li><strong>Nota cancelada porque o serviço não aconteceu:</strong> tire o valor do faturamento do mês. Ele não entra no <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal de receitas brutas</a>, na DASN-SIMEI nem na conta do limite (R$ 81 mil em 2026 e R$ 110 mil em 2027).</li>
<li><strong>Nota substituída:</strong> conte só a nota nova. Se você lançar as duas, o faturamento do ano fica inflado.</li>
<li><strong>Dinheiro devolvido ao cliente:</strong> registre a devolução no controle, para o saldo do caixa bater.</li></ul>
<p>Cancelar nota não serve para esconder faturamento. Se o serviço foi prestado e pago, a receita existe e precisa ser declarada, com nota ou sem.</p>
"""))

A.append(("codigo-de-tributacao-nacional-nfs-e-mei","Código de Tributação Nacional na NFS-e do MEI: como achar o seu (e o item da NBS)",
"O Código de Tributação Nacional tem 6 dígitos: item e subitem da LC 116 mais o desdobro nacional. Veja como o MEI acha o seu e preenche o item da NBS.",
"""<h1>Código de Tributação Nacional na NFS-e do MEI: como achar o seu (e o item da NBS)</h1>
<p>Na etapa <strong>Serviço</strong> do Emissor Nacional da NFS-e, o MEI precisa escolher o <strong>"Código de Tributação Nacional"</strong>. É o campo que mais trava quem emite a primeira nota: a lista é enorme, os nomes são técnicos e nenhum deles parece com o que você faz no dia a dia. Logo depois vem outro campo novo, o <strong>"Item da NBS correspondente ao serviço prestado"</strong>. Este guia mostra o que cada código significa, como achar o seu sem chutar e o que fazer quando a lista não aceita o código.</p>
<h2>Resposta curta</h2>
<p>O Código de Tributação Nacional tem <strong>6 dígitos</strong>: os 4 primeiros são o item e o subitem da lista de serviços da <strong>Lei Complementar 116/2003</strong> (a lei do ISS), e os 2 últimos são um desdobramento nacional criado para a NFS-e. Para achar o seu, parta da atividade do seu MEI, procure no campo por uma <strong>palavra-chave do serviço</strong> (não pelo código CNAE) e escolha a descrição que corresponde ao que você fez naquela nota. Depois, salve o serviço como favorito para não procurar de novo.</p>
<h2>Como o código é montado</h2>
<p>A LC 116 organiza os serviços em itens (por exemplo, o item 6 reúne serviços de cuidados pessoais, estética e atividades físicas) e subitens (6.01, 6.02...). Esses códigos têm 4 dígitos. O sistema nacional acrescentou mais 2, o <strong>desdobro</strong>, para separar serviços que estavam juntos no mesmo subitem. Por isso a dúvida "por que o código da NFS-e tem 6 dígitos se a LC 116 usa só 4?" é tão comum: o 01.07 da lei vira, por exemplo, <strong>01.07.01</strong> no emissor.</p>
<p>Na nota, o código aparece com ou sem pontos, conforme a tela (010701 e 01.07.01 são o mesmo código).</p>
<h2>Exemplos de códigos usados por MEIs</h2>
<table><tr><th>Código</th><th>Serviço (resumo)</th><th>Exemplo de MEI</th></tr>
<tr><td>01.01.01</td><td>Análise e desenvolvimento de sistemas</td><td>Desenvolvedor de sites e sistemas</td></tr>
<tr><td>01.07.01</td><td>Suporte técnico em informática</td><td>Técnico de manutenção de computadores</td></tr>
<tr><td>06.01.01</td><td>Barbearia, cabeleireiros, manicuros e pedicuros</td><td>Cabeleireiro, barbeiro, manicure</td></tr>
<tr><td>06.02.01</td><td>Esteticistas, tratamento de pele e congêneres</td><td>Esteticista, designer de sobrancelhas</td></tr>
<tr><td>08.02.01</td><td>Instrução, treinamento, orientação pedagógica</td><td>Professor particular, instrutor de cursos livres</td></tr></table>
<p>A tabela é só um ponto de partida. Confira sempre a descrição completa no próprio emissor, porque um mesmo subitem pode ter mais de um desdobro, e cada prefeitura pode limitar quais códigos aceita.</p>
<h2>Passo a passo para achar o seu código</h2>
<ol><li><strong>Veja a atividade do seu MEI.</strong> No Certificado da Condição de MEI (CCMEI), no Portal do Empreendedor, estão a ocupação principal e as secundárias.</li>
<li><strong>Pense no serviço da nota, não na empresa.</strong> O código descreve o que você prestou naquela nota. Se você faz manutenção de computadores e também dá aula de informática, cada serviço tem o seu código.</li>
<li><strong>Busque por palavra-chave.</strong> No campo "Código de Tributação Nacional", digite uma palavra do serviço (por exemplo, "cabeleireiro", "informática", "treinamento") e leia as opções que aparecem.</li>
<li><strong>Escolha a descrição mais específica.</strong> Se houver uma opção que descreve exatamente o seu serviço e outra genérica, fique com a específica.</li>
<li><strong>Confira se o serviço é permitido para o seu MEI.</strong> O serviço da nota precisa estar entre as atividades do seu CNPJ. Se não estiver, não basta achar um código parecido: é preciso incluir a ocupação no cadastro, se ela for permitida ao MEI.</li>
<li><strong>Salve como favorito.</strong> Depois da primeira nota, cadastre o serviço (código, NBS e descrição) para reaproveitar. Na emissão simplificada, exclusiva do MEI, você escolhe o serviço justamente a partir desses cadastros.</li></ol>
<h2>CNAE não é Código de Tributação Nacional</h2>
<p>É o erro mais comum. O CNAE (7 dígitos, como 9602-5/01) classifica a <strong>atividade da empresa</strong> no CNPJ. O Código de Tributação Nacional classifica o <strong>serviço da nota</strong> pela lista do ISS. Os dois conversam, mas não existe uma tabela oficial que transforme um no outro automaticamente. Use o CNAE para entender o que você pode fazer, e a busca por palavra-chave para achar o código da nota.</p>
<h2>"Item da NBS correspondente ao serviço prestado"</h2>
<p>A <strong>NBS</strong> (Nomenclatura Brasileira de Serviços) é outra classificação de serviços, com códigos de 9 dígitos no formato 1.XXXX.XX.XX. Ela ganhou importância com a Reforma Tributária, porque é usada para classificar as operações no IBS e na CBS. No Emissor Nacional, o campo aparece logo depois do Código de Tributação Nacional, e a lista costuma vir filtrada pelos itens compatíveis com o código escolhido.</p>
<ul><li>Escolha o item da NBS que descreve o mesmo serviço do Código de Tributação Nacional.</li>
<li>Se aparecer mais de uma opção parecida, leia a descrição completa e escolha a mais específica.</li>
<li>Para o MEI, a NBS <strong>não muda o valor do imposto</strong>: tudo continua no valor fixo mensal do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>. Ela serve para classificar a operação, inclusive para o cliente que é empresa.</li></ul>
<p>O que muda para o MEI com IBS e CBS em 2027 está no guia <a href="https://projects-betanull.github.io/mei-em-dia/mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal/">MEI na Reforma Tributária em 2027</a>.</p>
<h2>O emissor não aceita o código. E agora?</h2>
<ul><li><strong>O código não aparece na busca:</strong> tente sinônimos e palavras mais gerais ("manutenção", "reparação", "instrução"). Os nomes seguem a linguagem da lei, não a do dia a dia.</li>
<li><strong>O código aparece, mas a nota é rejeitada:</strong> o município do local da prestação pode não aceitar aquele código. Confira se escolheu o município certo no início da etapa Serviço; se estiver certo, procure o setor de ISS da prefeitura.</li>
<li><strong>Você emitiu com o código errado:</strong> a nota não pode ser editada. Substitua a nota ou cancele e emita de novo, como mostra o guia <a href="https://projects-betanull.github.io/mei-em-dia/cancelar-nfs-e-mei-emissor-nacional/">como cancelar NFS-e do MEI no Emissor Nacional</a>.</li></ul>
<h2>Depois da etapa Serviço</h2>
<p>Na etapa Valores, o bloco de tributação municipal vem travado para o MEI e o campo de tributos tem uma opção certa. Os dois estão explicados nos guias <a href="https://projects-betanull.github.io/mei-em-dia/tributacao-do-issqn-nfs-e-mei/">tributação do ISSQN na NFS-e do MEI</a> e <a href="https://projects-betanull.github.io/mei-em-dia/valor-aproximado-dos-tributos-nfs-e-mei/">valor aproximado dos tributos</a>. Emitida a nota, lance o valor no seu controle: ele entra no relatório mensal e conta para o limite do ano (R$ 81 mil em 2026 e R$ 110 mil em 2027).</p>
"""))

A.append(("nota-fiscal-mei-cliente-exterior","Nota fiscal MEI para cliente no exterior: como emitir a NFS-e de exportação de serviço",
"MEI com cliente de fora: tomador \"Exterior\", NIF, \"Há imunidade, exportação de serviço ou não incidência\", modo de prestação e valor em reais. E o limite?",
"""<h1>Nota fiscal MEI para cliente no exterior: como emitir a NFS-e de exportação de serviço</h1>
<p>Cada vez mais MEIs prestam serviço para clientes de fora: tradução, design, programação, aulas on-line, edição de vídeo. Na hora da nota, o Emissor Nacional da NFS-e mostra campos que não aparecem na nota comum, como <strong>NIF</strong>, <strong>"Modo de Prestação"</strong> e <strong>"Vínculo entre as partes"</strong>. Este guia mostra como preencher cada etapa, o que acontece com o imposto e por que esse dinheiro conta, sim, para o limite do MEI.</p>
<h2>Resposta curta</h2>
<p>O MEI pode prestar serviço para cliente no exterior e deve emitir a NFS-e pelo Emissor Nacional, como em qualquer serviço. Na etapa do cliente, escolha que ele está localizado no <strong>"Exterior"</strong>; na etapa do serviço, responda <strong>"Sim"</strong> à pergunta <strong>"Há imunidade, exportação de serviço ou não incidência"</strong> e indique exportação, se o resultado do serviço acontece fora do Brasil. O valor da nota vai <strong>em reais</strong>. O DAS continua o mesmo, e a receita <strong>entra no limite anual do MEI</strong> (R$ 81 mil em 2026 e R$ 110 mil em 2027).</p>
<h2>Antes de emitir: o que separar</h2>
<ul><li>Nome completo ou razão social do cliente e endereço no exterior (cidade, código postal, estado ou província e país).</li>
<li>O <strong>NIF</strong> do cliente, se ele tiver: é o número de identificação fiscal do país dele (o equivalente ao nosso CPF ou CNPJ).</li>
<li>A invoice ou o combinado com o valor na moeda estrangeira.</li>
<li>O comprovante do recebimento, com a data e o valor em reais que caiu na sua conta (banco, Wise, PayPal ou outra plataforma).</li></ul>
<h2>Etapa Pessoas: o cliente no exterior</h2>
<p>No bloco do tomador do serviço, o emissor pergunta <strong>"Onde está localizado"</strong>, com as opções <strong>"Brasil"</strong>, <strong>"Exterior"</strong> e <strong>"Tomador/Adquirente não informado"</strong>. Marque "Exterior". O campo de CPF/CNPJ dá lugar ao <strong>NIF</strong> e o endereço passa a ser o do exterior, com o país.</p>
<p>Se o cliente não tiver NIF ou não quiser informar, o emissor pede o motivo de não informar. Escolha o que corresponde à situação e guarde o contrato ou as mensagens que identificam o cliente.</p>
<h2>Etapa Serviço: exportação e comércio exterior</h2>
<ol><li><strong>País e município da prestação:</strong> se você trabalhou daqui, a distância, informe o Brasil e o seu município.</li>
<li><strong>Código de Tributação Nacional e item da NBS:</strong> os mesmos do serviço que você presta para clientes no Brasil. Se ainda não sabe qual é o seu, veja o guia <a href="https://projects-betanull.github.io/mei-em-dia/codigo-de-tributacao-nacional-nfs-e-mei/">Código de Tributação Nacional na NFS-e do MEI</a>.</li>
<li><strong>"Há imunidade, exportação de serviço ou não incidência":</strong> responda "Sim" e escolha <strong>exportação de serviço</strong> quando o resultado do serviço acontece no exterior. O emissor pede então o país em que o resultado se verificou.</li>
<li><strong>Descrição do serviço:</strong> descreva o que foi feito e o período (por exemplo, "Tradução de manual técnico, 40 páginas, novembro/2026"). Pode citar o número da invoice.</li></ol>
<p>Logo depois vem o bloco de <strong>comércio exterior</strong>:</p>
<table><tr><th>Campo</th><th>O que costuma ser marcado pelo MEI</th></tr>
<tr><td>Modo de Prestação</td><td><strong>Transfronteiriço</strong>, quando você presta o serviço do Brasil, a distância, para o cliente lá fora. As outras opções (consumo no Brasil, movimento temporário de pessoas físicas, consumo no exterior) são para quando o cliente vem até aqui ou você vai até lá.</td></tr>
<tr><td>Vínculo entre as partes</td><td>Sem vínculo com o tomador (quando o cliente não é empresa ligada à sua)</td></tr>
<tr><td>Moeda</td><td>A moeda da invoice (dólar, euro, libra...)</td></tr>
<tr><td>Valor do serviço em moeda estrangeira</td><td>O valor da invoice, na moeda dela</td></tr>
<tr><td>Mecanismo de apoio/fomento (prestador e tomador)</td><td>Nenhum, se não houve financiamento ou incentivo à exportação</td></tr>
<tr><td>Movimentação temporária de bens</td><td>Não, para serviço feito pela internet</td></tr></table>
<p>Os nomes podem variar um pouco entre versões do emissor, mas a lógica é essa. Na dúvida sobre um campo específico, vale confirmar com um contador antes da primeira nota.</p>
<h2>Etapa Valores: sempre em reais</h2>
<p>O <strong>valor do serviço prestado</strong> é informado em reais, mesmo que o cliente pague em outra moeda. As fontes oficiais consultadas não trazem uma regra específica de câmbio para a nota do MEI. O caminho mais seguro e fácil de comprovar é usar o <strong>valor em reais que efetivamente entrou na sua conta</strong>, guardar o comprovante e usar sempre o mesmo critério. O bloco de tributação municipal continua travado para o MEI, como explica o guia <a href="https://projects-betanull.github.io/mei-em-dia/tributacao-do-issqn-nfs-e-mei/">tributação do ISSQN na NFS-e do MEI</a>.</p>
<h2>E o imposto?</h2>
<p>A Lei Complementar 116/2003 diz que o ISS não incide sobre a exportação de serviços, desde que o resultado não se verifique no Brasil. Para o MEI, porém, isso não muda a conta: o ISS do MEI é o valor fixo de R$ 5 que já está no <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS</a>, e o DAS não depende do valor faturado nem de onde está o cliente. Não há imposto extra por exportar serviço.</p>
<p>Atenção a um ponto: um serviço feito aqui, cujo resultado acontece aqui, não vira exportação só porque o pagamento veio de fora. Exemplo: atender um turista estrangeiro no seu salão é serviço no Brasil.</p>
<h2>Conta para o limite do MEI?</h2>
<p><strong>Sim.</strong> Microempresas e empresas de pequeno porte do Simples têm um limite adicional para exportação, mas o MEI não. A própria Receita Federal, nas perguntas e respostas sobre o MEI, diz que o limite é um só, somando mercado interno e externo. Ou seja:</p>
<ul><li>em 2026, a soma do que você faturou no Brasil e no exterior não pode passar de <strong>R$ 81 mil</strong>;</li>
<li>em 2027, o teto passa a <strong>R$ 110 mil</strong>, como mostra o guia do <a href="https://projects-betanull.github.io/mei-em-dia/limite-mei-2027/">limite do MEI</a>.</li></ul>
<p>Com cliente que paga em dólar ou euro, o mesmo contrato vale mais ou menos em reais a cada mês. Some sempre o valor em reais e acompanhe o acumulado do ano, porque uma alta do câmbio pode aproximar você do limite sem que o volume de trabalho tenha mudado. Lance cada recebimento no <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal de receitas brutas</a>: a receita do exterior entra na linha de serviços, junto com a do Brasil.</p>
<h2>Errei a nota de exportação</h2>
<p>Como em qualquer NFS-e, a nota não pode ser editada depois de emitida. Use a substituição ou o cancelamento, conforme o prazo do seu município. O passo a passo está no guia <a href="https://projects-betanull.github.io/mei-em-dia/cancelar-nfs-e-mei-emissor-nacional/">como cancelar NFS-e do MEI no Emissor Nacional</a>.</p>
"""))

A.append(("emissao-simplificada-nfs-e-mei-servicos-favoritos","Emissão simplificada da NFS-e do MEI: como cadastrar \"Serviços Favoritos\" e emitir em 1 minuto",
"A emissão simplificada é exclusiva do MEI e usa os \"Serviços Favoritos\". Veja como cadastrar o favorito, emitir a nota e quando usar a emissão completa.",
"""<h1>Emissão simplificada da NFS-e do MEI: como cadastrar "Serviços Favoritos" e emitir em 1 minuto</h1>
<p>O Emissor Nacional da NFS-e tem duas formas de emitir nota: a <strong>emissão completa</strong>, com todas as etapas e campos, e a <strong>emissão simplificada</strong>, uma modalidade <strong>exclusiva do MEI</strong>. Na simplificada, você informa o cliente, escolhe um serviço já cadastrado e digita o valor. O segredo está no cadastro prévio, chamado <strong>"Serviços Favoritos"</strong>. Este guia mostra como preparar o emissor uma vez e emitir as próximas notas em cerca de um minuto, e em que casos a simplificada não serve.</p>
<h2>Resposta curta</h2>
<p>Antes da primeira emissão simplificada, confira as <strong>configurações</strong> (e-mail, telefone e valor aproximado dos tributos) e cadastre pelo menos um serviço em <strong>"Serviços Favoritos"</strong>, com município, apelido, Código de Tributação Nacional, item da NBS e descrição. Depois, na emissão simplificada, basta informar o cliente, escolher o favorito, digitar o valor e clicar em <strong>"Emitir NFS-e"</strong>. Para cliente no exterior ou situações tributárias especiais, use a emissão completa.</p>
<h2>Emissão simplificada x emissão completa</h2>
<table><tr><th></th><th>Emissão simplificada</th><th>Emissão completa</th></tr>
<tr><td>Quem pode usar</td><td>Só MEI</td><td>Todos os emissores</td></tr>
<tr><td>Serviço</td><td>Escolhido entre os "Serviços Favoritos"</td><td>Preenchido na etapa Serviço, campo a campo</td></tr>
<tr><td>O que você digita</td><td>Cliente, serviço favorito e valor</td><td>Pessoas, Serviço, Valores e revisão</td></tr>
<tr><td>Cliente no exterior (exportação)</td><td>Não</td><td>Sim</td></tr>
<tr><td>Tempo médio</td><td>Cerca de 1 minuto, depois do cadastro</td><td>Alguns minutos</td></tr></table>
<p>Na prática, a simplificada atende a maioria dos MEIs que prestam sempre os mesmos serviços para clientes no Brasil: manicure, cabeleireiro, professor particular, técnico de informática, designer, fotógrafo.</p>
<h2>Passo 1: confira as configurações</h2>
<p>No menu superior do emissor, abra as configurações (ícone de engrenagem) e confira:</p>
<ul><li><strong>E-mail</strong> e <strong>Telefone</strong>: dados de contato que aparecem na nota. Verifique o e-mail, se o emissor pedir.</li>
<li><strong>Valor aproximado dos tributos</strong>: para o MEI, a opção indicada é <strong>"Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)"</strong>. Alguns tutoriais mandam informar a alíquota do Simples, mas essa regra facilitada é para microempresas e empresas de pequeno porte; o MEI paga valor fixo e não tem alíquota. O motivo está no guia <a href="https://projects-betanull.github.io/mei-em-dia/valor-aproximado-dos-tributos-nfs-e-mei/">valor aproximado dos tributos na NFS-e do MEI</a>.</li></ul>
<p>Salve. Essa configuração vale para as próximas notas, inclusive as simplificadas.</p>
<h2>Passo 2: cadastre os "Serviços Favoritos"</h2>
<p>No menu superior, abra <strong>"Serviços Favoritos"</strong> (ícone de estrela) e clique em <strong>"+ Novo Serviço Favorito"</strong>. Preencha:</p>
<table><tr><th>Campo</th><th>O que colocar</th></tr>
<tr><td>Município</td><td>Onde o serviço costuma ser prestado (normalmente, o seu)</td></tr>
<tr><td>Apelido</td><td>Um nome curto para reconhecer na lista, como "Corte masculino" ou "Aula particular 1h"</td></tr>
<tr><td>Código de Tributação Nacional</td><td>O código de 6 dígitos do serviço (veja o guia <a href="https://projects-betanull.github.io/mei-em-dia/codigo-de-tributacao-nacional-nfs-e-mei/">Código de Tributação Nacional na NFS-e do MEI</a>)</td></tr>
<tr><td>Item da NBS</td><td>O item que descreve o mesmo serviço, quando o emissor pedir</td></tr>
<tr><td>Descrição do serviço</td><td>Um texto padrão, que você pode completar em cada nota</td></tr></table>
<p>Clique em <strong>"Salvar"</strong>. Você pode cadastrar vários favoritos: um para cada serviço diferente que presta, ou para o mesmo serviço em municípios diferentes.</p>
<p><strong>Dica de descrição:</strong> escreva o que é fixo ("Serviço de manutenção de computador") e deixe para completar na nota o que muda (data, quantidade, número do pedido).</p>
<h2>Passo 3: emita a nota pela emissão simplificada</h2>
<ol><li>Entre no Emissor Nacional (nfse.gov.br) com a conta gov.br ou o certificado digital.</li>
<li>Abra a opção de nova NFS-e e escolha a <strong>emissão simplificada</strong>.</li>
<li>Informe o <strong>CPF ou CNPJ do cliente</strong>. Quando o cliente é empresa, os dados costumam vir do cadastro da Receita.</li>
<li>Escolha o <strong>serviço favorito</strong> na lista.</li>
<li>Digite o <strong>valor do serviço</strong>.</li>
<li>Se quiser completar a descrição, clique no lápis ao lado do serviço prestado e acrescente o que mudou naquela nota.</li>
<li>Revise e clique em <strong>"Emitir NFS-e"</strong>.</li></ol>
<p>Depois de emitida, baixe o <strong>DANFSe em PDF</strong> (a versão para mandar ao cliente) e, se o cliente pedir, o <strong>XML</strong>. As notas ficam na consulta de notas emitidas.</p>
<h2>Quando usar a emissão completa</h2>
<p>A simplificada não cobre todas as situações. Use a completa quando:</p>
<ul><li>o cliente estiver no <strong>exterior</strong> (exportação de serviço), como mostra o guia <a href="https://projects-betanull.github.io/mei-em-dia/nota-fiscal-mei-cliente-exterior/">nota fiscal MEI para cliente no exterior</a>;</li>
<li>o ISS for devido no município do cliente ou houver alguma situação tributária específica;</li>
<li>você precisar de um campo que a simplificada não mostra (por exemplo, informações de obra ou de evento).</li></ul>
<p>Se a emissão simplificada não aceitar a nota ou não mostrar o campo de que você precisa, volte e faça pela completa. A nota tem o mesmo valor legal nas duas formas.</p>
<h2>E pelo celular?</h2>
<p>O aplicativo oficial <strong>NFS-e Mobile</strong> (Android e iOS) segue a mesma lógica: ele emite a partir dos serviços já cadastrados como favoritos no emissor web. Por isso, faça o cadastro dos favoritos no computador primeiro. Se estiver sem internet, a nota fica guardada como não transmitida e é enviada quando a conexão voltar; confira depois se ela foi emitida.</p>
<h2>Errei a nota simplificada</h2>
<p>Vale a mesma regra de qualquer NFS-e: a nota emitida não pode ser editada. Substitua ou cancele, conforme o prazo do seu município, como explica o guia <a href="https://projects-betanull.github.io/mei-em-dia/cancelar-nfs-e-mei-emissor-nacional/">como cancelar NFS-e do MEI no Emissor Nacional</a>. Se o erro estava no favorito (código ou descrição), corrija o cadastro antes da próxima nota.</p>
<h2>Depois de emitir</h2>
<p>A emissão rápida facilita esquecer o controle. Lance cada nota no seu controle financeiro no mesmo dia: o valor entra no relatório mensal de receitas brutas e conta para o limite do ano (R$ 81 mil em 2026 e R$ 110 mil em 2027). O imposto não muda: o MEI continua pagando o valor fixo do DAS.</p>
"""))

A.append(("alterar-atividade-mei-ocupacao-portal-do-empreendedor","Como alterar a atividade do MEI (ocupação principal e secundárias) no Portal do Empreendedor",
"No Portal do Empreendedor: \"Já sou MEI\" > \"Atualização Cadastral\". Troque a ocupação principal ou inclua até 15 secundárias, grátis. Veja o efeito no DAS e na nota.",
"""<h1>Como alterar a atividade do MEI (ocupação principal e secundárias) no Portal do Empreendedor</h1>
<p>Começou a fazer um serviço novo, passou a vender produtos além de prestar serviços ou abriu o MEI com a atividade errada? A atividade do MEI, chamada de <strong>ocupação</strong> no Portal do Empreendedor (e ligada a um código CNAE), pode ser trocada ou ampliada pela internet, de graça, em poucos minutos. Este guia mostra o caminho no portal, as regras de quantas ocupações você pode ter e o que muda no DAS e na nota fiscal depois da alteração.</p>
<h2>Resposta curta</h2>
<p>No Portal do Empreendedor, entre em <strong>"Já sou MEI"</strong>, abra a <strong>"Atualização Cadastral"</strong> do MEI e clique em <strong>"Solicitar"</strong>. Faça login com a conta gov.br (nível prata ou ouro), altere a <strong>ocupação principal</strong> ou inclua, altere ou remova até <strong>15 ocupações secundárias</strong>, aceite as declarações e confirme. A mudança é gratuita, vale na hora e gera um novo <strong>CCMEI</strong>. Só podem ser escolhidas ocupações permitidas ao MEI.</p>
<h2>Ocupação principal e ocupações secundárias</h2>
<ul><li><strong>Ocupação principal:</strong> é a atividade mais importante do seu negócio. Só existe uma.</li>
<li><strong>Ocupações secundárias:</strong> são as outras atividades que você também exerce. Podem ser até 15.</li></ul>
<p>As duas valem igualmente para trabalhar e emitir nota. Não é preciso trocar a principal só porque começou um serviço novo: basta incluí-lo como secundária. Troque a principal quando o negócio mudou de verdade (por exemplo, a costureira que passou a viver principalmente de confeitaria).</p>
<h2>Passo a passo no Portal do Empreendedor</h2>
<ol><li>Acesse o Portal do Empreendedor, no site gov.br, e clique em <strong>"Já sou MEI"</strong>.</li>
<li>Escolha o serviço de <strong>"Atualização Cadastral de MEI"</strong> e clique em <strong>"Solicitar"</strong>.</li>
<li>Entre com a conta gov.br do titular do MEI. É preciso ter nível prata ou ouro.</li>
<li>No quadro de dados para alteração, vá até as <strong>atividades</strong>.</li>
<li>Para trocar a principal, pesquise a nova ocupação pelo nome e selecione. Para as secundárias, inclua, altere ou remova as ocupações que quiser, até o total de 15.</li>
<li>Confira também os outros dados (endereço, telefone, e-mail, forma de atuação), já que o formulário é o mesmo.</li>
<li>Leia e marque as <strong>declarações</strong>, clique em <strong>"Continuar"</strong> e depois em <strong>"Confirmar"</strong>.</li>
<li>Emita o novo <strong>CCMEI</strong> (Certificado da Condição de Microempreendedor Individual) e guarde o PDF. Ele é o documento que comprova as novas atividades.</li></ol>
<p>Os nomes dos botões podem mudar um pouco quando o portal é atualizado, mas o caminho é este. Desconfie de sites que cobram para fazer a alteração: pelo portal oficial ela é gratuita.</p>
<h2>Quais ocupações podem ser escolhidas</h2>
<p>O portal só mostra as ocupações permitidas ao MEI, que estão na lista oficial do Simples Nacional (Anexo XI da Resolução CGSN 140/2018). Ficam de fora, em geral, as profissões regulamentadas e as atividades intelectuais, como médico, advogado, engenheiro, psicólogo e muitas da área de tecnologia.</p>
<p>Se a atividade que você passou a exercer não está na lista, não adianta escolher uma ocupação "parecida". Exercer atividade não permitida é motivo de <strong>desenquadramento</strong> do MEI: nesse caso, a comunicação deve ser feita até o último dia útil do mês seguinte ao fato, e a empresa passa a ser microempresa, com outras obrigações. Converse com um contador antes de decidir.</p>
<h2>O que muda no DAS</h2>
<p>O valor do DAS depende do tipo de atividade, não da quantidade de ocupações. Em 2026, com o salário mínimo de R$ 1.621:</p>
<table><tr><th>Tipo de atividade</th><th>DAS mensal em 2026</th></tr>
<tr><td>Só comércio ou indústria (INSS + R$ 1 de ICMS)</td><td>R$ 82,05</td></tr>
<tr><td>Só serviços (INSS + R$ 5 de ISS)</td><td>R$ 86,05</td></tr>
<tr><td>Comércio e serviços (INSS + R$ 1 + R$ 5)</td><td>R$ 87,05</td></tr></table>
<p>Ou seja: se você era só prestador de serviço e incluiu uma ocupação de comércio, o DAS sobe R$ 1. Se era só comércio e incluiu um serviço, sobe R$ 5. A mudança aparece nas guias seguintes; confira o valor ao gerar o próximo DAS. Em 2027, os valores mudam com o novo salário mínimo, como explica o guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI 2026 e 2027</a>.</p>
<h2>Prefeitura e licenças</h2>
<p>Alterar a ocupação no portal não substitui as exigências do município. Dependendo da atividade e do endereço, a prefeitura pode pedir consulta prévia, alvará, licença sanitária ou outra providência. Isso vale principalmente para alimentos, beleza, saúde e atividades com atendimento ao público no endereço. Na dúvida, procure a sala do empreendedor ou o setor de licenciamento da sua cidade.</p>
<h2>E a nota fiscal?</h2>
<p>O serviço da nota precisa estar entre as ocupações do seu CNPJ. Por isso, inclua a atividade <strong>antes</strong> de faturar o serviço novo. Depois da alteração:</p>
<ul><li>no Emissor Nacional da NFS-e, procure o <strong>Código de Tributação Nacional</strong> do serviço novo, como mostra o guia <a href="https://projects-betanull.github.io/mei-em-dia/codigo-de-tributacao-nacional-nfs-e-mei/">Código de Tributação Nacional na NFS-e do MEI</a>;</li>
<li>cadastre o serviço novo nos favoritos, se você usa a <a href="https://projects-betanull.github.io/mei-em-dia/emissao-simplificada-nfs-e-mei-servicos-favoritos/">emissão simplificada</a>;</li>
<li>se passou a vender produtos, a nota de venda (NF-e) segue as regras do seu estado.</li></ul>
<h2>Quantas vezes dá para alterar?</h2>
<p>Não há limite de alterações: o MEI pode atualizar as ocupações sempre que o negócio mudar, enquanto o CNPJ estiver ativo. O que importa é que o cadastro reflita o que você realmente faz. Uma boa prática é revisar as ocupações uma vez por ano, junto com a DASN-SIMEI.</p>
<h2>Depois da alteração</h2>
<p>A receita das ocupações novas soma no mesmo faturamento do MEI e conta para o limite do ano (R$ 81 mil em 2026 e R$ 110 mil em 2027). No relatório mensal, separe o que veio de comércio e de indústria do que veio de serviços, porque a DASN-SIMEI pede os valores por tipo de atividade.</p>
"""))

A.append(("baixa-do-mei-como-encerrar-cnpj","Baixa do MEI: como encerrar o CNPJ no Portal do Empreendedor (e o que fazer depois)",
"Baixa do MEI pelo Portal do Empreendedor: \"Já sou MEI\" > \"Baixa de MEI\" > \"Solicitar baixa\". É grátis, dívidas não impedem. Veja o DAS do mês e a DASN de extinção.",
"""<h1>Baixa do MEI: como encerrar o CNPJ no Portal do Empreendedor (e o que fazer depois)</h1>
<p>Fim de ano é quando muita gente decide fechar o MEI: o negócio não andou, virou emprego com carteira ou o faturamento vai passar do limite. A baixa é feita pela internet, de graça, em poucos minutos. O que costuma dar problema é o que vem depois: o DAS do mês da baixa, a declaração de extinção e as dívidas que continuam existindo. Este guia mostra o caminho no Portal do Empreendedor e a lista do que fazer antes e depois de encerrar.</p>
<h2>Resposta curta</h2>
<p>No Portal do Empreendedor, entre em <strong>"Já sou MEI"</strong>, abra o serviço <strong>"Baixa de MEI"</strong> e clique em <strong>"Solicitar baixa"</strong>. Faça login com a conta gov.br, confira os dados, marque a declaração de baixa e confirme. A baixa é gratuita e vale na hora. <strong>Dívidas não impedem a baixa</strong>, mas passam a ser cobradas da pessoa física. Depois, pague o DAS até o mês da baixa e entregue a <strong>DASN-SIMEI de extinção</strong> no prazo.</p>
<h2>Antes de dar baixa: a lista de conferência</h2>
<ul><li><strong>Emita as últimas notas fiscais</strong> dos serviços e vendas já feitos. Depois da baixa, o CNPJ não emite mais nota.</li>
<li><strong>Se tem empregado</strong>, faça o desligamento no eSocial antes de pedir a baixa.</li>
<li><strong>Some o faturamento do ano</strong> até a data da baixa: você vai precisar dele na declaração de extinção. Se usa o <a href="https://projects-betanull.github.io/mei-em-dia/relatorio-mensal-de-receitas-brutas-mei/">relatório mensal de receitas brutas</a>, o total já está pronto.</li>
<li><strong>Veja se não é o caso de só mudar a atividade.</strong> Se o problema é a ocupação, a <a href="https://projects-betanull.github.io/mei-em-dia/alterar-atividade-mei-ocupacao-portal-do-empreendedor/">atualização cadastral</a> resolve sem fechar o CNPJ.</li>
<li><strong>Escolha a data.</strong> O DAS é cobrado pelo mês inteiro (veja abaixo). Dar baixa no último dia do mês ou no primeiro dia do mês seguinte faz diferença de uma guia.</li></ul>
<h2>Passo a passo da baixa no Portal do Empreendedor</h2>
<ol><li>Acesse o Portal do Empreendedor, no gov.br, e clique em <strong>"Já sou MEI"</strong>.</li>
<li>Escolha <strong>"Baixa de MEI"</strong> e clique em <strong>"Solicitar baixa"</strong>.</li>
<li>Entre com a conta gov.br do titular (em geral, nível prata ou ouro).</li>
<li>Confira os dados do CNPJ que aparecem na tela.</li>
<li>Leia e marque a <strong>declaração de baixa</strong>.</li>
<li>Confirme o pedido. A baixa é registrada na hora.</li>
<li>Guarde o comprovante. Depois, emita a <strong>Certidão de Baixa de Inscrição no CNPJ</strong> no site da Receita Federal, pela emissão do comprovante de inscrição e situação cadastral.</li></ol>
<p>Não existe taxa para a baixa feita pelo próprio MEI. Desconfie de sites que cobram para "fechar o CNPJ".</p>
<h2>O DAS do mês da baixa</h2>
<p>O DAS do MEI não é proporcional: <strong>o mês da baixa conta inteiro</strong>. Veja dois exemplos:</p>
<table><tr><th>Data da baixa</th><th>Últimas guias a pagar</th></tr>
<tr><td>31 de março</td><td>DAS de março (vence em 20 de abril)</td></tr>
<tr><td>1º de abril</td><td>DAS de março (vence em 20 de abril) e DAS de abril (vence em 20 de maio)</td></tr></table>
<p>Em 2026, cada guia custa R$ 82,05 (comércio ou indústria), R$ 86,05 (serviços) ou R$ 87,05 (os dois). As guias continuam disponíveis no PGMEI depois da baixa, e as que estiverem em atraso podem ser parceladas. Valores e vencimentos estão no guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI</a>.</p>
<h2>A DASN-SIMEI de extinção</h2>
<p>Quem dá baixa entrega uma declaração anual especial, a <strong>DASN-SIMEI de extinção</strong>, com o faturamento de 1º de janeiro até a data da baixa. O prazo depende do mês do encerramento:</p>
<table><tr><th>Mês da baixa</th><th>Prazo da declaração de extinção</th></tr>
<tr><td>Janeiro a abril</td><td>Até 30 de junho do mesmo ano</td></tr>
<tr><td>Maio a dezembro</td><td>Até o último dia do mês seguinte ao da baixa</td></tr></table>
<p>Exemplo: quem der baixa em dezembro de 2026 entrega a declaração de extinção até <strong>31 de janeiro de 2027</strong>. Atrasar gera multa de 2% ao mês sobre os tributos declarados, com mínimo de R$ 50. Se a declaração do ano anterior ainda não foi entregue, faça as duas. O passo a passo da declaração está no guia da <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">DASN-SIMEI</a>.</p>
<h2>E as dívidas?</h2>
<p>A baixa não depende de estar em dia. Pela Lei Complementar 123/2006, o MEI pode encerrar mesmo com DAS em atraso, mas os débitos não somem: o titular continua responsável por eles, que podem ser cobrados no CPF e ir para a dívida ativa.</p>
<p>Há uma novidade importante: a <strong>LC 238/2026</strong> perdoa a parte do INSS do DAS vencida até 13 de outubro de 2026, de forma automática, a partir de 1º de janeiro de 2027. O ICMS e o ISS da guia não entram no perdão. A exigência de pagar em dia as guias do primeiro semestre de 2027 vale para quem continua MEI. Se você está pensando em fechar com dívida antiga, entenda as regras no guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS e do perdão das dívidas</a> antes de decidir.</p>
<h2>INSS depois da baixa</h2>
<p>As contribuições pagas no DAS continuam valendo para a aposentadoria e outros benefícios. Quem para de contribuir mantém a qualidade de segurado por um período (em geral, 12 meses depois da última contribuição, podendo chegar a 24 meses para quem já tem mais de 120 contribuições). Quem continua trabalhando por conta própria, sem CNPJ, pode contribuir como contribuinte individual.</p>
<h2>Prefeitura, estado e alvarás</h2>
<p>A baixa pelo portal é comunicada aos outros órgãos, mas na prática vale conferir. Depois de alguns dias, consulte sua inscrição municipal (e a estadual, se vendia produtos) e, se ainda aparecer ativa, peça o encerramento na prefeitura ou na Secretaria da Fazenda do estado.</p>
<h2>Posso abrir outro MEI depois?</h2>
<p>Pode. O número do CNPJ antigo não volta, mas você pode abrir um novo MEI no futuro, desde que não tenha dois ao mesmo tempo e cumpra as regras de enquadramento. Dívidas antigas no seu CPF podem atrapalhar, por isso resolva as pendências antes.</p>
"""))

A.append(("ccmei-como-emitir-certificado-mei","CCMEI: como emitir o certificado do MEI no Portal do Empreendedor (e para que serve)",
"CCMEI no Portal do Empreendedor: \"Já sou MEI\" > \"Emissão de Comprovante (CCMEI)\". É grátis, não vence e mostra ocupações e situação. Veja a diferença para o cartão CNPJ.",
"""<h1>CCMEI: como emitir o certificado do MEI no Portal do Empreendedor (e para que serve)</h1>
<p>O banco pediu o "certificado do MEI" para abrir a conta PJ, o fornecedor quer um documento que prove que você é MEI ou você acabou de mudar de atividade e precisa do comprovante novo. Em todos esses casos, o documento é o <strong>CCMEI</strong>, o Certificado da Condição de Microempreendedor Individual. Ele é emitido de graça, pela internet, quantas vezes você quiser. Este guia mostra onde emitir, o que o certificado traz e como ele se diferencia do cartão CNPJ.</p>
<h2>Resposta curta</h2>
<p>No Portal do Empreendedor, no gov.br, clique em <strong>"Já sou MEI"</strong> e depois em <strong>"Emissão de Comprovante (CCMEI)"</strong>. Entre com a conta gov.br, informe o CPF ou o CNPJ, clique em <strong>"Continuar"</strong> e baixe o PDF. O CCMEI é gratuito, <strong>não tem prazo de validade</strong> e mostra a situação do MEI no dia em que foi emitido. Por isso, quando alguém pedir, emita um novo.</p>
<h2>Passo a passo para emitir o CCMEI</h2>
<ol><li>Acesse o Portal do Empreendedor, no site gov.br.</li>
<li>Clique em <strong>"Já sou MEI"</strong>.</li>
<li>Escolha <strong>"Emissão de Comprovante (CCMEI)"</strong>. Em algumas versões do portal, o nome aparece como "Emitir comprovante" ou "Emissão do Certificado".</li>
<li>Entre com a conta gov.br do titular. Prefira o nível prata ou ouro: com o nível bronze, alguns serviços do portal ficam limitados.</li>
<li>Informe o CPF ou o CNPJ e clique em <strong>"Continuar"</strong>.</li>
<li>O certificado aparece em PDF. Baixe, salve no celular e imprima se precisar.</li></ol>
<p>Não existe "segunda via": o documento é gerado na hora, com os dados atuais do cadastro. Desconfie de sites que cobram para emitir o CCMEI; o serviço oficial é gratuito.</p>
<h2>O que aparece no CCMEI</h2>
<table><tr><th>Informação</th><th>O que conferir</th></tr>
<tr><td>Nome empresarial e nome fantasia</td><td>O nome empresarial do MEI é formado pelo número do CNPJ e o nome do titular</td></tr>
<tr><td>CNPJ e data de abertura</td><td>Se o número bate com o que você informa nas notas e no banco</td></tr>
<tr><td>Endereço</td><td>Se está atualizado; mudanças se fazem pela atualização cadastral</td></tr>
<tr><td>Ocupação principal e secundárias</td><td>Se incluem tudo o que você faz e vende</td></tr>
<tr><td>Forma de atuação</td><td>Estabelecimento fixo, internet, porta a porta etc.</td></tr>
<tr><td>Situação cadastral e enquadramento no SIMEI</td><td>Deve aparecer ativa e enquadrada</td></tr></table>
<p>O certificado também traz a declaração de enquadramento como MEI e o termo de dispensa de alvará e licença de funcionamento para atividades de baixo risco, nos termos da lei.</p>
<h2>Para que serve</h2>
<ul><li><strong>Abrir conta PJ</strong> e pedir crédito para o negócio.</li>
<li><strong>Cadastro em fornecedores</strong>, atacados e plataformas que vendem só para CNPJ.</li>
<li><strong>Contratos com clientes empresas</strong>, que costumam pedir o comprovante antes do primeiro pagamento.</li>
<li><strong>Prefeitura e licenças:</strong> o CCMEI comprova a dispensa de alvará para atividades de baixo risco. Atividades de risco maior podem precisar de licença municipal mesmo assim.</li>
<li><strong>Conferir o próprio cadastro:</strong> depois de <a href="https://projects-betanull.github.io/mei-em-dia/alterar-atividade-mei-ocupacao-portal-do-empreendedor/">alterar a atividade do MEI</a>, emita o CCMEI novo para ter certeza de que a mudança entrou.</li></ul>
<h2>Validade: por que pedem um CCMEI "recente"</h2>
<p>O CCMEI não vence. Ele é uma fotografia do cadastro no dia da emissão. Bancos e empresas costumam pedir um certificado emitido há pouco tempo (é comum ver 30, 60 ou 90 dias) porque querem saber a situação atual, não porque exista prazo em lei. Como a emissão é imediata e gratuita, o mais simples é emitir um novo sempre que alguém pedir.</p>
<h2>CCMEI ou cartão CNPJ?</h2>
<table><tr><th></th><th>CCMEI</th><th>Cartão CNPJ</th></tr>
<tr><td>Nome oficial</td><td>Certificado da Condição de Microempreendedor Individual</td><td>Comprovante de Inscrição e de Situação Cadastral</td></tr>
<tr><td>Onde emitir</td><td>Portal do Empreendedor</td><td>Site da Receita Federal</td></tr>
<tr><td>O que comprova</td><td>Que a empresa é MEI, as ocupações e a dispensa de alvará</td><td>Os dados cadastrais do CNPJ (atividades em CNAE, endereço, situação)</td></tr>
<tr><td>Quem costuma pedir</td><td>Bancos, prefeitura, fornecedores</td><td>Clientes empresas, órgãos públicos, cadastros em geral</td></tr></table>
<p>Na dúvida, mande os dois: ambos são gratuitos e saem na hora. Quem dá baixa no MEI emite outro documento, a certidão de baixa do CNPJ, como mostra o guia da <a href="https://projects-betanull.github.io/mei-em-dia/baixa-do-mei-como-encerrar-cnpj/">baixa do MEI</a>.</p>
<h2>CCMEI digital pelo aplicativo</h2>
<p>O aplicativo do MEI, da Receita Federal, emite uma versão simplificada do certificado, com <strong>QR code</strong>: quem recebe aponta a câmera do celular e confere a autenticidade. É prático para mostrar na hora, mas para abrir conta, assinar contrato ou participar de licitação prefira o PDF completo do portal.</p>
<h2>Antes de mandar o CCMEI para alguém</h2>
<ul><li>Confira se o nome fantasia e o endereço são os que você usa com clientes e no banco.</li>
<li>Veja se a ocupação do serviço ou produto que você vai vender aparece no certificado. Se não aparecer, inclua antes de fechar negócio, porque a nota fiscal precisa bater com as atividades do CNPJ.</li>
<li>Mande o PDF original, sem editar. Um arquivo alterado perde valor como comprovante.</li>
<li>Guarde uma cópia junto com os comprovantes do DAS e as notas do mês: no fim do ano, isso facilita a declaração anual.</li></ul>
<h2>Os dados do CCMEI estão errados</h2>
<p>O certificado só mostra o que está no cadastro. Se o endereço, a ocupação ou a forma de atuação estão errados, corrija pela atualização cadastral do MEI no próprio Portal do Empreendedor e emita o CCMEI de novo. Se a situação aparece diferente de ativa, verifique pendências: DAS em atraso não impede a emissão, mas a falta da <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">DASN-SIMEI</a> por vários anos pode levar ao cancelamento do CNPJ.</p>
"""))

A.append(("parcelamento-das-mei-como-parcelar","Parcelamento do DAS MEI: como parcelar guias atrasadas (e quando esperar o perdão)",
"Como parcelar o DAS atrasado do MEI: em até 60 vezes, parcela mínima de R$ 50, pedido no Portal do Simples Nacional ou no e-CAC. Veja quando vale esperar o perdão da LC 238/2026.",
"""<h1>Parcelamento do DAS MEI: como parcelar guias atrasadas (e quando esperar o perdão)</h1>
<p>Ficou com alguns meses de DAS sem pagar e o valor acumulado assustou? O MEI pode juntar as guias atrasadas e dividir tudo em parcelas mensais, sem contador e sem custo para pedir. Mas, no fim de 2026, há um detalhe que muda a conta: parte dessas dívidas vai ser perdoada pela LC 238/2026 a partir de 1º de janeiro de 2027. Este guia mostra as regras do parcelamento, o passo a passo e como decidir entre parcelar agora ou esperar.</p>
<h2>Resposta curta</h2>
<p>O parcelamento do MEI é pedido no <strong>Portal do Simples Nacional</strong>, em "MEI – Serviços", ou no <strong>e-CAC</strong>, com conta gov.br prata ou ouro. A dívida pode ser dividida em <strong>até 60 parcelas</strong>, com <strong>parcela mínima de R$ 50</strong>. O pedido só vale depois que você <strong>paga a primeira parcela</strong> até o vencimento. Antes de pedir, entregue as DASN-SIMEI em atraso. E se as suas guias atrasadas venceram <strong>até 13 de outubro de 2026</strong>, a parte do INSS delas entra no perdão: vale a pena esperar janeiro antes de parcelar.</p>
<h2>As regras do parcelamento do MEI</h2>
<table><tr><th>Regra</th><th>Como funciona</th></tr>
<tr><td>Número de parcelas</td><td>Até 60. Também dá para escolher menos parcelas.</td></tr>
<tr><td>Parcela mínima</td><td>R$ 50. Por isso, uma dívida de R$ 300 sai em no máximo 6 parcelas.</td></tr>
<tr><td>Multa</td><td>Multa de mora de 20% sobre cada guia, aplicada ao consolidar a dívida.</td></tr>
<tr><td>Juros</td><td>Taxa Selic acumulada, mais 1% no mês do pagamento de cada parcela.</td></tr>
<tr><td>Quando começa a valer</td><td>Só depois do pagamento da 1ª parcela, dentro do vencimento.</td></tr>
<tr><td>Quando é cancelado</td><td>Com 3 parcelas sem pagamento, seguidas ou não.</td></tr></table>
<p>Como as parcelas seguintes recebem juros, elas costumam ficar um pouco maiores que a primeira. Pagar em dia evita que a dívida volte a crescer.</p>
<h2>Antes de pedir: entregue as declarações</h2>
<p>O sistema só consolida os débitos de anos com a declaração anual entregue. Se ficou alguma <a href="https://projects-betanull.github.io/mei-em-dia/dasn-simei-declaracao-anual-mei/">DASN-SIMEI</a> para trás, entregue primeiro. A DASN em atraso gera multa própria, de no mínimo R$ 50 por ano, que não entra nesse parcelamento. Depois de entregar, os débitos podem levar alguns dias para aparecer no sistema.</p>
<h2>Passo a passo para parcelar o DAS</h2>
<ol><li>Acesse o <strong>Portal do Simples Nacional</strong> e entre em "MEI – Serviços". O login usa o CNPJ, o CPF do responsável e o código de acesso do Simples Nacional. Quem prefere a conta gov.br usa o e-CAC, no serviço "Parcelamento – Microempreendedor Individual".</li>
<li>Abra o menu de parcelamento e escolha <strong>"Pedido de Parcelamento"</strong>.</li>
<li>Confira a lista de guias em atraso que o sistema mostra, com multa e juros já somados.</li>
<li>Escolha o número de parcelas, respeitando o limite de 60 e a parcela mínima de R$ 50.</li>
<li>Clique em <strong>"Concluir"</strong>. O sistema gera o recibo de adesão.</li>
<li>Emita a guia da 1ª parcela e pague <strong>até o vencimento</strong>. Sem esse pagamento, o pedido perde o efeito.</li>
<li>Nos meses seguintes, use a opção <strong>"Emissão de Parcela"</strong> para gerar cada DAS. A guia do mês fica disponível a partir do dia 10 e vence no último dia útil.</li></ol>
<p>Atenção: o código de acesso do Simples Nacional não funciona no e-CAC, e a senha gov.br não entra no Portal do Simples Nacional. Use o caminho que corresponde ao login que você tem. Os nomes dos menus podem mudar com atualizações; se não encontrar algum, procure por "parcelamento" no próprio portal.</p>
<h2>Parcelar agora ou esperar o perdão de janeiro?</h2>
<p>A LC 238/2026 perdoou a <strong>parte do INSS</strong> das guias de DAS vencidas <strong>até 13 de outubro de 2026</strong>, com multa e juros. Segundo a PGFN e a Receita Federal, o cancelamento é automático e será feito nos sistemas a partir de 1º de janeiro de 2027. Quem já pagou não recebe o dinheiro de volta. O guia do <a href="https://projects-betanull.github.io/mei-em-dia/das-mei-valor-vencimento/">DAS MEI</a> explica o perdão em detalhe.</p>
<p>Na prática, o INSS é a maior parte de cada guia: R$ 81,05 dos R$ 82,05 a R$ 87,05 do DAS de 2026. Por isso, a decisão depende de quando as suas guias venceram:</p>
<ul><li><strong>Só guias vencidas até 13/10/2026:</strong> a maior parte do valor deve sumir em janeiro. Parcelar agora pode significar pagar uma conta que seria perdoada. Faz mais sentido esperar a atualização dos sistemas e parcelar só o que sobrar, que é a parte de ICMS e ISS.</li>
<li><strong>Guias vencidas depois de 13/10/2026</strong> (o DAS de setembro, que venceu em 20 de outubro, em diante): essas não entram no perdão. Pague logo, à vista se puder, ou parcele.</li>
<li><strong>Já tem um parcelamento em andamento:</strong> a lei alcança também os débitos que estão parcelados. Não pare de pagar as parcelas esperando o perdão: com 3 parcelas em aberto o parcelamento é cancelado, e a regra é seguir pagando até a Receita atualizar os valores.</li></ul>
<p>Há ainda uma condição que vale para todo mundo: para manter o perdão, quem continua MEI precisa pagar em dia o DAS das competências de janeiro a junho de 2027. Este é o pior momento para acumular uma guia nova em atraso.</p>
<h2>E se a dívida já estiver na Dívida Ativa?</h2>
<p>Guias atrasadas há mais tempo podem ter sido enviadas para cobrança. Nesse caso, o parcelamento do Simples Nacional não as alcança, e o PGMEI deixa de gerar a guia. A parte do INSS fica com a PGFN e é negociada no portal <strong>Regularize</strong>, nas opções de consultar e negociar a dívida inscrita. A PGFN costuma abrir editais de negociação com condições próprias para o MEI; confira no Regularize o que está aberto. A parte de ICMS e ISS inscrita fica com o estado ou o município, cada um com regras próprias.</p>
<h2>Posso pedir um segundo parcelamento?</h2>
<p>Pode. Desde dezembro de 2022, o MEI não fica mais limitado a um pedido por ano. Quem já teve parcelamento e quer reparcelar paga uma entrada maior: 10% da dívida consolidada se já houve um parcelamento, ou 20% se houve mais de um, nunca menos de R$ 50. Para fazer um novo pedido com um parcelamento ainda ativo, é preciso desistir do anterior.</p>
<h2>Erros que fazem o parcelamento falhar</h2>
<ul><li><strong>Não pagar a 1ª parcela a tempo.</strong> A guia vencida não pode ser reemitida: é preciso desistir e pedir de novo.</li>
<li><strong>Pagar parcela pela metade.</strong> Para o sistema, parcela paga a menor conta como não paga.</li>
<li><strong>Esquecer o DAS do mês.</strong> O parcelamento cobre só o passado. A guia do mês continua sendo devida no dia 20.</li>
<li><strong>Dar baixa achando que a dívida some.</strong> A <a href="https://projects-betanull.github.io/mei-em-dia/baixa-do-mei-como-encerrar-cnpj/">baixa do MEI</a> encerra o CNPJ, mas as dívidas continuam e podem ser cobradas no CPF do titular.</li></ul>
<p>Para não voltar a atrasar, deixe um lembrete fixo para o dia 15 e separe o valor do DAS assim que entrar o primeiro pagamento do mês. Com o perdão condicionado aos pagamentos de 2027, a pontualidade vale mais do que nunca.</p>
"""))

# ---------------------------------------------------------------------------
# META: dados extras de cada guia.
#   grupo: nf | obr | ctrl | fin  (seção na página inicial)
#   pub/mod: datas de publicação e da última mudança real de conteúdo.
#            Ao alterar o texto de um guia, atualize "mod" SÓ desse guia.
#   resumo: 2-3 itens do quadro "Resposta rápida" no topo.
#   faq: perguntas frequentes (aparecem na página e na marcação FAQPage).
#   rel: 3 guias para o bloco "Leia também".
#   gratis: True mostra o quadro da planilha gratuita.
#   tit: título curto (até 60 caracteres) para a tag <title>, que é o que aparece no Google.
#        O h1 da página continua sendo o título completo do guia.
# Guia novo sem META ainda funciona, mas sem esses blocos e com a data de hoje.
# ---------------------------------------------------------------------------
GRUPOS=[("obr","Impostos, prazos e obrigações do MEI","mei"),("nf","Nota fiscal","mei"),("ctrl","Organização financeira do MEI","mei"),("fin","Finanças pessoais","financas")]
META={
"parcelamento-das-mei-como-parcelar":dict(grupo="obr",pub="2026-12-22",mod="2026-12-22",gratis=True,tit="Parcelamento do DAS MEI: como parcelar e quando esperar",
 resumo=["Até <strong>60 parcelas</strong>, mínima de <strong>R$ 50</strong>, pedido no Portal do Simples Nacional (\"Pedido de Parcelamento\") ou no e-CAC.",
  "O pedido só vale depois do pagamento da <strong>1ª parcela</strong>. Três parcelas em aberto cancelam o parcelamento.",
  "Guias vencidas até <strong>13/10/2026</strong> têm a parte do INSS perdoada a partir de janeiro de 2027: vale esperar antes de parcelar."],
 faq=[("Em quantas vezes posso parcelar o DAS do MEI?","Em até 60 parcelas mensais, com parcela mínima de R$ 50. Também é possível escolher menos parcelas."),
  ("Preciso entregar a DASN-SIMEI antes de parcelar?","Sim. O sistema só consolida débitos de anos com a declaração anual entregue. Entregue as DASN-SIMEI em atraso primeiro."),
  ("Vale parcelar dívidas que entram no perdão da LC 238/2026?","A parte do INSS das guias vencidas até 13/10/2026 deve ser cancelada a partir de 1º/01/2027, e o que já foi pago não volta. Quem só tem essas guias pode esperar a atualização e parcelar o que sobrar. Quem já tem parcelamento deve continuar pagando.")],
 rel=["das-mei-valor-vencimento","dasn-simei-declaracao-anual-mei","baixa-do-mei-como-encerrar-cnpj"]),
"ccmei-como-emitir-certificado-mei":dict(grupo="obr",pub="2026-12-18",mod="2026-12-18",tit="CCMEI: como emitir o certificado do MEI (grátis)",
 resumo=["Caminho: <strong>\"Já sou MEI\" > \"Emissão de Comprovante (CCMEI)\"</strong>, com a conta gov.br. Informe CPF ou CNPJ e baixe o PDF.",
  "O CCMEI é gratuito e <strong>não vence</strong>: mostra o cadastro no dia da emissão. Emita um novo sempre que pedirem.",
  "É diferente do <strong>cartão CNPJ</strong>, emitido no site da Receita. O CCMEI comprova a condição de MEI e a dispensa de alvará de baixo risco."],
 faq=[("O CCMEI tem validade?","Não há prazo de validade em lei. O certificado mostra a situação do MEI na data de emissão; bancos e empresas costumam pedir um emitido recentemente por política própria."),
  ("Quanto custa emitir o CCMEI?","Nada. A emissão pelo Portal do Empreendedor é gratuita e pode ser repetida quantas vezes for preciso."),
  ("Qual a diferença entre CCMEI e cartão CNPJ?","O CCMEI, emitido no Portal do Empreendedor, comprova a condição de MEI, as ocupações e a dispensa de alvará. O cartão CNPJ, emitido no site da Receita Federal, é o comprovante de inscrição e situação cadastral do CNPJ.")],
 rel=["alterar-atividade-mei-ocupacao-portal-do-empreendedor","baixa-do-mei-como-encerrar-cnpj","dasn-simei-declaracao-anual-mei"]),
"baixa-do-mei-como-encerrar-cnpj":dict(grupo="obr",pub="2026-12-15",mod="2026-12-15",gratis=True,tit="Baixa do MEI: como encerrar o CNPJ e o que fazer depois",
 resumo=["Caminho: <strong>\"Já sou MEI\" > \"Baixa de MEI\" > \"Solicitar baixa\"</strong>. É grátis e vale na hora; dívidas não impedem.",
  "O DAS do mês da baixa é devido <strong>inteiro</strong>. Baixa no fim do mês evita uma guia a mais.",
  "DASN-SIMEI de extinção: baixa de janeiro a abril, até 30/06; de maio a dezembro, até o <strong>último dia do mês seguinte</strong> (baixa em dez/2026: até 31/01/2027)."],
 faq=[("Posso dar baixa no MEI com dívidas?","Pode. A baixa não depende de estar em dia, mas os débitos continuam existindo e podem ser cobrados do titular, no CPF."),
  ("Qual o prazo da DASN-SIMEI de extinção?","Se a baixa for de janeiro a abril, até 30 de junho do mesmo ano. Se for de maio a dezembro, até o último dia do mês seguinte ao da baixa."),
  ("Preciso pagar o DAS do mês em que dei baixa?","Sim. O DAS do MEI não é proporcional: o mês da baixa é cobrado inteiro, com vencimento no dia 20 do mês seguinte.")],
 rel=["dasn-simei-declaracao-anual-mei","parcelamento-das-mei-como-parcelar","ccmei-como-emitir-certificado-mei"]),
"alterar-atividade-mei-ocupacao-portal-do-empreendedor":dict(grupo="obr",sim=True,pub="2026-12-11",mod="2026-12-11",gratis=True,tit="Alterar atividade do MEI no Portal do Empreendedor",
 resumo=["Caminho: <strong>\"Já sou MEI\" > \"Atualização Cadastral de MEI\" > \"Solicitar\"</strong>, com login gov.br prata ou ouro. É grátis e vale na hora.",
  "O MEI tem <strong>1 ocupação principal</strong> e até <strong>15 secundárias</strong>, todas da lista de ocupações permitidas.",
  "Incluir comércio num MEI só de serviços soma R$ 1 ao DAS; incluir serviço num MEI só de comércio soma R$ 5. Emita o novo CCMEI no fim."],
 faq=[("Quantas atividades o MEI pode ter?","Uma ocupação principal e até 15 ocupações secundárias, todas escolhidas da lista de ocupações permitidas ao MEI."),
  ("Alterar a atividade do MEI custa alguma coisa?","Não. A atualização cadastral pelo Portal do Empreendedor é gratuita e feita pelo próprio MEI, com a conta gov.br."),
  ("Mudar a atividade muda o valor do DAS?","Pode mudar. O DAS soma R$ 1 de ICMS para comércio ou indústria e R$ 5 de ISS para serviços. Quem passa a ter as duas atividades paga os dois valores.")],
 rel=["das-mei-valor-vencimento","codigo-de-tributacao-nacional-nfs-e-mei","baixa-do-mei-como-encerrar-cnpj"]),
"emissao-simplificada-nfs-e-mei-servicos-favoritos":dict(grupo="nf",pub="2026-12-08",mod="2026-12-08",gratis=True,tit="Emissão simplificada NFS-e MEI: Serviços Favoritos",
 resumo=["A <strong>emissão simplificada</strong> é exclusiva do MEI: você informa o cliente, escolhe um serviço cadastrado e digita o valor.",
  "Antes, cadastre o serviço em <strong>\"Serviços Favoritos\"</strong> (estrela no menu): município, apelido, Código de Tributação Nacional, item da NBS e descrição.",
  "Para cliente no exterior ou situação tributária especial, use a <strong>emissão completa</strong>."],
 faq=[("Quem pode usar a emissão simplificada da NFS-e?","Só o MEI. Os demais emissores usam a emissão completa do Emissor Nacional."),
  ("Por que não aparece nenhum serviço na emissão simplificada?","Porque a emissão simplificada usa os \"Serviços Favoritos\". Cadastre pelo menos um serviço em \"+ Novo Serviço Favorito\", com o Código de Tributação Nacional e a descrição, e ele passa a aparecer na lista."),
  ("Dá para emitir nota para cliente no exterior pela emissão simplificada?","Não. A exportação de serviço exige a emissão completa, com o tomador no exterior e os campos de comércio exterior.")],
 rel=["codigo-de-tributacao-nacional-nfs-e-mei","nota-fiscal-mei","valor-aproximado-dos-tributos-nfs-e-mei"]),
"nota-fiscal-mei-cliente-exterior":dict(grupo="nf",sim=True,pub="2026-12-04",mod="2026-12-04",gratis=True,tit="Nota fiscal MEI para cliente no exterior: como emitir",
 resumo=["No tomador, escolha <strong>\"Exterior\"</strong>; o CPF/CNPJ dá lugar ao <strong>NIF</strong> e ao endereço de fora.",
  "Na etapa Serviço, responda \"Sim\" em <strong>\"Há imunidade, exportação de serviço ou não incidência\"</strong> e preencha o bloco de comércio exterior (serviço a distância: <strong>Transfronteiriço</strong>).",
  "O valor vai em reais, o DAS não muda e a receita <strong>conta para o limite do MEI</strong>: não há limite extra de exportação."],
 faq=[("MEI pode emitir nota fiscal para cliente no exterior?","Pode. A NFS-e é emitida pelo Emissor Nacional, com o tomador localizado no \"Exterior\", o NIF do cliente (se houver) e as informações de comércio exterior. O valor da nota é informado em reais."),
  ("O faturamento do exterior conta para o limite do MEI?","Sim. Segundo a Receita Federal, o limite do MEI é um só, somando mercado interno e externo. O limite adicional de exportação vale para ME e EPP do Simples, não para o MEI."),
  ("O MEI paga mais imposto ao exportar serviço?","Não. O MEI paga o valor fixo mensal do DAS, que não depende do faturamento nem de onde está o cliente.")],
 rel=["limite-mei-2027","codigo-de-tributacao-nacional-nfs-e-mei","nota-fiscal-mei"]),
"codigo-de-tributacao-nacional-nfs-e-mei":dict(grupo="nf",pub="2026-12-01",mod="2026-12-01",gratis=True,tit="Código de Tributação Nacional MEI: como achar na NFS-e",
 resumo=["O <strong>Código de Tributação Nacional</strong> tem 6 dígitos: item e subitem da LC 116 mais o desdobro nacional (ex.: 01.07.01, suporte técnico em informática).",
  "Busque no campo por uma <strong>palavra-chave do serviço</strong>, não pelo CNAE, e escolha a descrição mais específica.",
  "No <strong>\"Item da NBS correspondente ao serviço prestado\"</strong>, escolha o item que descreve o mesmo serviço. Para o MEI, a NBS não muda o DAS."],
 faq=[("Por que o Código de Tributação Nacional tem 6 dígitos se a LC 116 usa 4?","Os 4 primeiros dígitos são o item e o subitem da lista da LC 116. Os 2 últimos são um desdobramento nacional criado para a NFS-e, que separa serviços que estavam juntos no mesmo subitem. Exemplo: o subitem 01.07 vira 01.07.01."),
  ("O Código de Tributação Nacional é o mesmo que o CNAE do MEI?","Não. O CNAE classifica a atividade da empresa no CNPJ; o Código de Tributação Nacional classifica o serviço da nota pela lista do ISS. Não há conversão oficial automática entre os dois."),
  ("O item da NBS muda o imposto do MEI?","Não. O MEI continua pagando o valor fixo mensal do DAS. A NBS só classifica o serviço, o que é usado na Reforma Tributária para IBS e CBS.")],
 rel=["nota-fiscal-mei","alterar-atividade-mei-ocupacao-portal-do-empreendedor","nota-fiscal-mei-cliente-exterior"]),
"cancelar-nfs-e-mei-emissor-nacional":dict(grupo="nf",pub="2026-11-27",mod="2026-11-27",gratis=True,tit="Como cancelar NFS-e MEI no Emissor Nacional (e substituir)",
 resumo=["Nas notas emitidas do Emissor Nacional, clique nos <strong>três pontinhos</strong> da nota e escolha cancelar ou substituir.",
  "O prazo de cancelamento é definido pelo <strong>município</strong>, até 730 dias. Fora das regras, aparece <strong>\"Solicitar Análise Fiscal\"</strong> e a prefeitura decide.",
  "Se o serviço foi prestado e só há erro na nota, <strong>substitua</strong>. Nota cancelada sai do faturamento do mês; o DAS não muda."],
 faq=[("Qual o prazo para cancelar NFS-e do MEI no Emissor Nacional?","Depende do município. O Sistema Nacional aceita cancelamento automático por até 730 dias da emissão, mas cada prefeitura pode fixar prazo e valor menores. Em Várzea Grande (MT), por exemplo, o pedido vai até o quinto dia do mês seguinte ao da emissão. Fora das regras, o emissor mostra \"Solicitar Análise Fiscal\"."),
  ("Por que não aparece a opção de cancelar a NFS-e?","Quando a nota não cumpre as condições de cancelamento automático do município, o emissor troca a opção por \"Solicitar Análise Fiscal\". Também não dá para cancelar se o cliente já confirmou a nota, se há análise pendente ou se a prefeitura bloqueou a nota."),
  ("Cancelar NFS-e muda o DAS do MEI?","Não. O MEI paga valor fixo no DAS, sem ISS calculado por nota. O que muda é o controle: a nota cancelada sai do faturamento do mês, do relatório mensal e da conta do limite anual.")],
 rel=["nota-fiscal-mei","tributacao-do-issqn-nfs-e-mei","relatorio-mensal-de-receitas-brutas-mei"]),
"tributacao-do-issqn-nfs-e-mei":dict(grupo="nf",pub="2026-11-24",mod="2026-12-11",gratis=True,tit="Tributação do ISSQN MEI na NFS-e: o que marcar",
 resumo=["MEI que presta serviço no Brasil fica em <strong>\"Operação tributável\"</strong>; o emissor costuma preencher e travar esse bloco sozinho.",
  "O aviso de que as informações de Tributação Municipal <strong>não podem ser alteradas</strong> é normal: o ISS do MEI é pago no DAS, em valor fixo de R$ 5 por mês.",
  "Na pergunta de retenção, o MEI fica <strong>sem retenção</strong> do ISSQN."],
 faq=[("Por que a tributação municipal da NFS-e do MEI não pode ser alterada?","Porque o ISS do MEI não é calculado em cada nota. Ele é pago no DAS mensal, em valor fixo, pelo Simples Nacional. Por isso o Emissor Nacional preenche e trava o bloco de tributação municipal."),
  ("Qual a tributação do ISSQN do MEI na nota fiscal de serviço?","Para serviço prestado no Brasil, \"Operação tributável\". As outras opções (imunidade, exportação de serviço e não incidência) são para casos especiais."),
  ("O cliente pode reter ISS da nota do MEI?","Não. O MEI recolhe o ISS em valor fixo no DAS e a NFS-e de MEI sai sem retenção do ISSQN. Se um cliente descontar o ISS por engano, peça a devolução.")],
 rel=["valor-aproximado-dos-tributos-nfs-e-mei","nota-fiscal-mei","cancelar-nfs-e-mei-emissor-nacional"]),
"imposto-de-renda-mei-parcela-isenta-2027":dict(grupo="obr",pub="2026-11-17",mod="2026-11-17",gratis=True,tit="Parcela isenta do MEI no IR 2027: como calcular",
 resumo=["A parcela isenta é um percentual da receita bruta do ano: <strong>8%</strong> no comércio e na indústria, <strong>16%</strong> no transporte de passageiros e <strong>32%</strong> nos serviços.",
  "Parcela tributável = lucro (receita − despesas comprovadas) − parcela isenta. Se o lucro for menor, ele é todo isento.",
  "Com a Lei 15.270/2025, quem tem até <strong>R$ 60 mil</strong> de rendimentos tributáveis em 2026 não paga IR, mas pode ser obrigado a declarar."],
 faq=[("Quanto do lucro do MEI é isento de Imposto de Renda?","Sem contabilidade completa, é isento o valor de 8% da receita bruta anual no comércio e na indústria, 16% no transporte de passageiros e 32% nos serviços, limitado ao lucro. O que passar disso é rendimento tributável."),
  ("Como calcular a parte tributável do MEI?","Lucro apurado (receita bruta menos despesas comprovadas) menos a parcela isenta. Exemplo: serviços com R$ 60 mil de receita e R$ 12 mil de despesas têm R$ 48 mil de lucro, R$ 19.200 isentos e R$ 28.800 tributáveis."),
  ("O MEI precisa declarar Imposto de Renda em 2027?","Só se cumprir algum critério de obrigatoriedade, que a Receita divulga no começo de 2027. Na declaração de 2026, o principal era ter mais de R$ 35.584 de rendimentos tributáveis, contando a parcela tributável do MEI e outras rendas."),
  ("A isenção de até R$ 5 mil vale para o MEI?","Vale para a pessoa física. Na declaração de 2027, rendimentos tributáveis de até R$ 60 mil no ano, incluindo a parte tributável do lucro do MEI, ficam com imposto zero, e há desconto parcial até R$ 88.200."),
  ("A DASN-SIMEI substitui a declaração do Imposto de Renda?","Não. A DASN-SIMEI é a declaração anual da empresa e informa o faturamento. O IRPF é a declaração da pessoa física, com regras e prazo próprios.")],
 rel=["dasn-simei-declaracao-anual-mei","separar-dinheiro-pessoal-e-da-empresa-mei","das-mei-valor-vencimento"]),
"valor-aproximado-dos-tributos-nfs-e-mei":dict(grupo="nf",pub="2026-11-12",mod="2026-11-27",tit="Valor aproximado dos tributos MEI: o que colocar na NFS-e",
 resumo=["O MEI marca <strong>\"Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)\"</strong>.",
  "O artigo 8º do Decreto 8.264/2014 torna essa informação <strong>facultativa para o MEI</strong>, que paga os impostos em valor fixo no DAS.",
  "A opção pode ficar salva nas configurações do Emissor Nacional (ícone de engrenagem)."],
 faq=[("Qual a diferença entre preencher os valores monetários, configurar os percentuais e não informar?","Na primeira, você digita em reais a estimativa de tributos de cada NFS-e. Na segunda, cadastra percentuais e o emissor calcula a estimativa sozinho. Na terceira, \"Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)\", a nota sai sem a estimativa, que é o indicado para o MEI."),
  ("O que o MEI coloca em valor aproximado dos tributos na nota fiscal?","A opção \"Não informar nenhum valor estimado para os Tributos (Decreto 8.264/2014)\". O artigo 8º desse decreto torna a informação facultativa para o MEI."),
  ("O MEI é obrigado a informar os tributos na NFS-e?","Não. A Lei 12.741/2012 exige a informação nas vendas ao consumidor, mas o Decreto 8.264/2014 tornou a regra facultativa para o MEI."),
  ("O MEI deve marcar \"Informar alíquota do Simples Nacional\"?","Não precisa. Essa opção é a regra facilitada do artigo 9º do Decreto 8.264/2014 para microempresas e empresas de pequeno porte do Simples, que têm alíquota. O MEI paga valor fixo no DAS e pode simplesmente não informar, pelo artigo 8º."),
  ("Informei um valor de tributos por engano. Vou pagar mais imposto?","Não. O campo é só informativo para o cliente. O imposto do MEI é o valor fixo mensal do DAS, que não muda com o que aparece nesse campo.")],
 rel=["tributacao-do-issqn-nfs-e-mei","nota-fiscal-mei","mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal"]),
"mei-2027-o-que-muda":dict(grupo="obr",sim=True,pub="2026-11-12",mod="2026-12-23",gratis=True,tit="Tabela MEI 2027: tudo o que muda e o calendário do ano",
 resumo=["Limite sobe para <strong>R$ 110 mil</strong> e o MEI pode ter <strong>até 2 empregados</strong> (LC 238/2026).",
  "O DAS muda com o novo salário mínimo. A parcela de R$ 1 de CBS e IBS também está prevista, mas a cobrança desses tributos foi adiada para <strong>1º de março</strong>.",
  "Nas vendas a pessoa física, a DASN-SIMEI poderá servir de documento fiscal. Dívidas do INSS do DAS vencidas até 13/10/2026 são perdoadas."],
 faq=[("Quando começam a valer as mudanças do MEI em 2027?","Em 1º de janeiro de 2027: limite de R$ 110 mil, até 2 empregados e perdão das dívidas do INSS do DAS. A cobrança da CBS e do IBS, da Reforma Tributária, foi adiada para 1º de março. O DAS com o novo salário mínimo começa na guia de janeiro, que vence em 22 de fevereiro."),
  ("O que o MEI deve fazer ainda em 2026?","Conferir o faturamento do ano contra o limite de R$ 81 mil, não contratar o segundo empregado antes de janeiro, consultar as dívidas que entram no perdão e testar o acesso gov.br ao Emissor Nacional da NFS-e."),
  ("O MEI vai acabar com a Reforma Tributária?","Não. O MEI continua existindo e pagando os impostos em valor fixo no DAS, que passa a incluir uma parcela de CBS e IBS.")],
 rel=["limite-mei-2027","das-mei-valor-vencimento","imposto-de-renda-mei-parcela-isenta-2027"]),
"mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal":dict(grupo="nf",pub="2026-11-10",mod="2026-12-23",tit="Reforma tributária adiada para março: o que muda no MEI",gratis=True,
 resumo=["A cobrança da CBS e do IBS foi adiada de 1º/1 para <strong>1º/3/2027</strong>. A decisão do STF já vale, mas o plenário ainda vai julgá-la.",
  "Para o MEI, a parcela prevista é de <strong>R$ 1 por mês</strong> no DAS. Falta orientação oficial sobre as guias de janeiro e fevereiro. O DAS continua sendo pago normalmente.",
  "A Resolução CGSN 190/2026 passa a exigir documento fiscal em toda venda, mas a <strong>DASN-SIMEI poderá servir de documento fiscal</strong> nas vendas a pessoa física (Resolução CGSN 195/2026).",
  "Para empresas e órgãos públicos, a nota continua obrigatória. O MEI segue dispensado de destacar IBS e CBS na nota."],
 faq=[("A Reforma Tributária foi adiada para o MEI?","A cobrança da CBS e do IBS passou de 1º de janeiro para 1º de março de 2027, por acordo homologado no STF em 21/12/2026. A decisão não cita o MEI, e falta orientação sobre a parcela de R$ 1 prevista no DAS de janeiro e fevereiro. O plenário do STF ainda vai julgar o acordo."),
  ("O limite de R$ 110 mil do MEI também foi adiado?","Não. O novo limite e a possibilidade de ter até 2 empregados vêm da Lei Complementar 238/2026, que não faz parte do acordo sobre a Reforma. A previsão continua sendo 1º de janeiro de 2027."),
  ("O MEI vai ter que emitir nota fiscal para pessoa física em 2027?","A Resolução CGSN 190/2026 retirou a dispensa a partir de 2027, mas a Resolução CGSN 195/2026 e o Decreto 13.140/2026 permitem usar a DASN-SIMEI como documento fiscal nas vendas a consumidor final pessoa física sem CNPJ. Se o cliente pedir a nota, ela deve ser emitida."),
  ("O MEI precisa destacar IBS e CBS na nota fiscal?","Não. A Resolução CGSN 190/2026 mantém o MEI dispensado de destacar IBS e CBS nos documentos fiscais, porque esses tributos são pagos em valor fixo dentro do DAS."),
  ("O DAS do MEI vai aumentar em 2027?","Sim, principalmente por causa do novo salário mínimo, que define a parte do INSS. Além disso, a regulamentação prevê uma parcela fixa de R$ 1 de CBS e IBS, cuja cobrança geral foi adiada para março. O valor exato aparece no Portal do Empreendedor depois do decreto do salário mínimo.")],
 rel=["nota-fiscal-mei","das-mei-valor-vencimento","nfs-e-nacional-simples-nacional-novembro-2026-mei"]),
"limite-mei-2027":dict(grupo="obr",sim=True,pub="2026-10-30",mod="2026-11-08",tit="Limite do MEI 2027: R$ 110 mil (e R$ 81 mil em 2026)",gratis=True,
 resumo=["Em 2026 o limite continua em <strong>R$ 81 mil</strong>. Pela LC 238/2026, sobe para <strong>R$ 110 mil em 2027</strong> e <strong>R$ 140 mil em 2028</strong>.",
  "Não existe limite mensal. Quem abre o MEI em 2027 tem R$ 9.166,67 por mês de atividade.",
  "Passou até 20% (R$ 132 mil em 2027): DAS complementar e vira ME em janeiro. Acima disso, o desenquadramento volta a janeiro."],
 faq=[("O limite de R$ 110 mil já vale em 2026?","Não. Até 31 de dezembro de 2026 o limite é de R$ 81 mil. O novo teto vale para o faturamento a partir de 1º de janeiro de 2027."),
  ("Quanto o MEI pode faturar por mês em 2027?","Não existe limite mensal, só o anual de R$ 110 mil. A média é de R$ 9.166,67 por mês, mas você pode faturar mais em um mês e menos em outro."),
  ("Vendas sem nota fiscal contam para o limite?","Sim. O limite considera o faturamento bruto: tudo o que você recebeu com vendas e serviços, com ou sem nota fiscal.")],
 rel=["mei-2027-o-que-muda","mei-pode-ter-funcionario","das-mei-valor-vencimento"]),
"relatorio-mensal-de-receitas-brutas-mei":dict(grupo="obr",pub="2026-10-30",mod="2026-11-17",tit="Relatório mensal do MEI: o que é e como preencher",gratis=True,
 resumo=["É obrigatório para todo MEI, mas <strong>não é enviado ao governo</strong>: você preenche, assina e guarda.",
  "Prazo: até o <strong>dia 20 do mês seguinte</strong>.",
  "Guarde os relatórios e as notas fiscais por <strong>5 anos</strong>."],
 faq=[("Preciso enviar o relatório mensal para algum lugar?","Não. Ele fica com você, junto com as notas fiscais de compras e vendas do mês, e serve de prova do faturamento em caso de fiscalização."),
  ("E se eu não faturei nada no mês?","O mais seguro é preencher o relatório com os valores zerados e guardá-lo, para manter a sequência de meses documentada."),
  ("O relatório mensal ajuda na declaração anual?","Sim. A soma dos 12 relatórios dá o faturamento do ano, separado em comércio, indústria e serviços, que é exatamente o que a DASN-SIMEI pede.")],
 rel=["planilha-relatorio-mensal-mei-gratis","dasn-simei-declaracao-anual-mei","limite-mei-2027"]),
"das-mei-valor-vencimento":dict(grupo="obr",pub="2026-10-30",mod="2026-12-23",tit="DAS MEI 2026 e 2027: valor, vencimento e atraso",gratis=True,
 resumo=["Em 2026: <strong>R$ 82,05</strong> (comércio/indústria), <strong>R$ 86,05</strong> (serviços) ou <strong>R$ 87,05</strong> (os dois). Vence no <strong>dia 20</strong>.",
  "Em 2027 o valor sobe com o novo salário mínimo (previsão de R$ 88,05 a R$ 93,05), mais uma parcela fixa de R$ 1 de CBS e IBS prevista pela Reforma, cuja cobrança geral foi adiada para março.",
  "A parte do INSS das dívidas vencidas até 13/10/2026 será perdoada automaticamente em 2027, se você pagar em dia as guias das competências de janeiro a junho de 2027."],
 faq=[("Preciso pagar o DAS se não faturei nada?","Sim. O DAS é um valor fixo mensal e é devido mesmo nos meses sem faturamento."),
  ("Preciso pedir o perdão das dívidas do DAS?","Não. Segundo a PGFN e a Receita Federal, o cancelamento da parte do INSS vencida até 13/10/2026 é automático a partir de 1º de janeiro de 2027. Para manter o perdão, pague em dia o DAS das competências de janeiro a junho de 2027 (guias que vencem de fevereiro a julho)."),
  ("Quando sai o valor oficial do DAS 2027?","Depois que o governo publicar o decreto do salário mínimo de 2027, o que costuma acontecer no fim de dezembro. O valor novo vale a partir da guia de janeiro, paga em fevereiro.")],
 rel=["parcelamento-das-mei-como-parcelar","mei-reforma-tributaria-2027-ibs-cbs-nota-fiscal","dasn-simei-declaracao-anual-mei"]),
"dasn-simei-declaracao-anual-mei":dict(grupo="obr",pub="2026-10-30",mod="2026-11-17",tit="DASN-SIMEI 2027: prazo e passo a passo da declaração",gratis=True,
 resumo=["A declaração do ano de 2026 vai até <strong>31 de maio de 2027</strong> e já pode ser enviada em janeiro.",
  "Informa a receita bruta do ano, a parte de comércio/indústria e se teve empregado. É obrigatória mesmo sem faturamento.",
  "Atraso gera multa de 2% ao mês sobre os impostos, com mínimo de <strong>R$ 50</strong>."],
 faq=[("Quem não faturou nada precisa entregar a DASN-SIMEI?","Sim. A entrega é obrigatória para todo MEI que esteve ativo no ano, mesmo com faturamento zero."),
  ("Na declaração de 2027 já vale o limite de R$ 110 mil?","Não. A declaração de 2027 é sobre o faturamento de 2026, cujo limite é de R$ 81 mil. O teto de R$ 110 mil vale para o faturamento de 2027, declarado em 2028."),
  ("A DASN-SIMEI substitui o imposto de renda da pessoa física?","Não. São declarações diferentes: a DASN-SIMEI é da empresa, e a obrigação de declarar o IR como pessoa física depende das suas rendas."),
  ("Errei a declaração. Dá para corrigir?","Sim. Envie uma declaração retificadora para o mesmo ano pelo Portal do Empreendedor, preenchendo todos os campos de novo.")],
 rel=["relatorio-mensal-de-receitas-brutas-mei","imposto-de-renda-mei-parcela-isenta-2027","limite-mei-2027"]),
"nota-fiscal-mei":dict(grupo="nf",pub="2026-10-30",mod="2026-11-17",tit="Como emitir nota fiscal MEI e quando ela é obrigatória",gratis=True,
 resumo=["Hoje a nota é obrigatória para vendas e serviços a <strong>empresas (CNPJ)</strong> e órgãos públicos.",
  "Para pessoa física, só se o cliente pedir. Em 2027, a regra geral passa a exigir documento fiscal, mas a DASN-SIMEI poderá cumprir esse papel nessas vendas.",
  "A NFS-e de serviços é emitida de graça no <strong>Emissor Nacional</strong> (nfse.gov.br)."],
 faq=[("O MEI precisa emitir nota para pessoa física?","Em 2026, só se o cliente pedir. Para 2027, veja a seção \"O que muda em 2027\" acima: a regra geral passa a exigir documento fiscal, mas a DASN-SIMEI poderá cumprir esse papel nessas vendas."),
  ("Emitir nota fiscal de serviço tem custo?","Não. O Emissor Nacional da NFS-e (site e app) é gratuito; basta a conta gov.br nível prata ou ouro."),
  ("Venda sem nota entra no faturamento?","Sim. Ela entra no relatório mensal e conta para o limite anual de faturamento.")],
 rel=["codigo-de-tributacao-nacional-nfs-e-mei","emissao-simplificada-nfs-e-mei-servicos-favoritos","valor-aproximado-dos-tributos-nfs-e-mei"]),
"mei-pode-ter-funcionario":dict(grupo="obr",sim=True,pub="2026-10-30",mod="2026-11-08",tit="MEI pode ter funcionário? Regras e custo em 2026 e 2027",
 resumo=["Em 2026 o MEI pode ter <strong>1 empregado</strong>. A partir de 1º/01/2027, pela LC 238/2026, até <strong>2</strong>.",
  "Cada um recebe salário mínimo ou piso da categoria. Encargos: <strong>3% de INSS + 8% de FGTS</strong>.",
  "Custo direto em 2026: cerca de R$ 1.799 por empregado, mais 20% a 25% de 13º, férias e reservas."],
 faq=[("Posso contratar o segundo funcionário ainda em 2026?","Não. Em 2026 o limite continua sendo de 1 empregado, e contratar o segundo tira a empresa do MEI. A regra de até 2 vale a partir de 1º de janeiro de 2027."),
  ("Onde registro o funcionário do MEI?","No eSocial, no módulo simplificado, antes de a pessoa começar a trabalhar. Os encargos são pagos em uma guia única (DAE).")],
 rel=["limite-mei-2027","controle-financeiro-mei","das-mei-valor-vencimento"]),
"controle-financeiro-mei":dict(grupo="ctrl",sim=True,pub="2026-10-30",mod="2026-11-08",tit="Controle financeiro para MEI: passo a passo com exemplo",
 resumo=["Separe a conta da empresa da pessoal e registre <strong>toda</strong> entrada e saída, com ou sem nota.",
  "Feche o mês até o dia 20: pague o DAS, preencha o relatório mensal e veja lucro, margem e uso do limite.",
  "Defina uma retirada fixa para você, com base no lucro médio."],
 faq=[("O MEI é obrigado a ter controle financeiro?","O MEI não precisa ter contabilidade formal, mas é obrigado a preencher o relatório mensal de receitas brutas e a guardar as notas fiscais de compras e vendas. Na prática, isso exige registrar todas as receitas."),
  ("Preciso registrar as despesas também?","Para o governo, o essencial são as receitas. Mas sem as despesas você não sabe o seu lucro, que é o número que mostra se o negócio vale a pena e quanto você pode retirar."),
  ("Posso usar minha conta pessoal para o MEI?","Pode, mas não é recomendado. Com uma conta só, fica muito difícil separar o que é do negócio, e o controle perde a utilidade."),
  ("Quanto tempo leva por mês?","Lançando as vendas no dia a dia, o fechamento do mês leva de 15 a 30 minutos.")],
 rel=["separar-dinheiro-pessoal-e-da-empresa-mei","relatorio-mensal-de-receitas-brutas-mei","limite-mei-2027"]),
"separar-dinheiro-pessoal-e-da-empresa-mei":dict(grupo="ctrl",pub="2026-10-30",mod="2026-11-17",tit="MEI: como separar o dinheiro pessoal do da empresa",
 resumo=["Receba e pague tudo do negócio por uma <strong>conta PJ</strong> separada.",
  "Defina uma retirada mensal fixa de cerca de <strong>60% a 70% do lucro médio</strong>.",
  "Registre a retirada como \"retirada do dono\", não como despesa."],
 faq=[("O MEI é obrigado a ter conta PJ?","Não há obrigação legal, mas a conta separada é a forma mais simples de saber o que é do negócio e o que é seu."),
  ("Quanto o MEI pode retirar por mês?","Não existe valor fixo por lei. Um ponto de partida é retirar de 60% a 70% do lucro médio dos últimos 3 meses e deixar o resto como reserva do negócio.")],
 rel=["controle-financeiro-mei","imposto-de-renda-mei-parcela-isenta-2027","reserva-de-emergencia"]),
"planilha-relatorio-mensal-mei-gratis":dict(grupo="obr",pub="2026-10-30",mod="2026-11-17",tit="Planilha Relatório Mensal MEI grátis (Excel e Google)",
 resumo=["Planilha <strong>gratuita</strong>: você digita os valores do mês e o relatório sai no modelo oficial, pronto para imprimir.",
  "Soma o total do mês, o acumulado do ano e os valores da DASN-SIMEI.","Funciona no Excel e no Google Planilhas. Download direto, sem cadastro."],
 faq=[("A planilha grátis funciona no celular?","Sim, pelo app do Google Planilhas ou do Excel. Para imprimir, é mais fácil pelo computador."),
  ("Preciso me cadastrar para baixar?","Não. O download é direto pelo botão da página."),
  ("Posso usar a planilha para 2026?","Sim. Basta mudar o ano na aba \"Valores do ano\". O modelo do relatório é o mesmo."),
  ("Preciso imprimir o relatório ou posso guardar em PDF?","O relatório precisa ser assinado e guardado por 5 anos com as notas do mês. O caminho mais seguro é imprimir e assinar; se preferir o PDF, guarde também as notas e confirme com um contador se o formato atende ao seu caso."),
  ("O que faço nos meses sem faturamento?","Deixe os valores zerados, imprima o relatório do mês e guarde, para manter a sequência documentada.")],
 rel=["relatorio-mensal-de-receitas-brutas-mei","dasn-simei-declaracao-anual-mei","controle-financeiro-mei"]),
"como-fazer-orcamento-pessoal":dict(grupo="fin",pub="2026-10-30",mod="2026-11-08",
 resumo=["Parta da renda <strong>líquida</strong> e anote um mês inteiro de gastos.",
  "Divida em 50% necessidades, 30% desejos e 20% futuro (60-30-10 no começo também vale).",
  "Transforme em limites por categoria e guarde a parte do futuro assim que o dinheiro cair."],
 faq=[("E se as necessidades passarem de 50% da renda?","É comum no Brasil. Comece com 60-30-10 e vá aumentando a parte do futuro aos poucos."),
  ("Como fazer orçamento com renda variável?","Use a média dos últimos 3 meses, ou o menor valor entre eles, para ficar mais seguro.")],
 rel=["reserva-de-emergencia","como-sair-das-dividas","separar-dinheiro-pessoal-e-da-empresa-mei"]),
"reserva-de-emergencia":dict(grupo="fin",pub="2026-10-30",mod="2026-11-08",tit="Reserva de emergência: quanto guardar e onde deixar",
 resumo=["Guarde de <strong>3 a 6 meses de despesas</strong> (renda estável) ou de <strong>6 a 12 meses</strong> (autônomo ou MEI).",
  "Deixe em aplicação segura e com resgate no mesmo dia, como Tesouro Selic ou CDB com liquidez diária.",
  "Comece com a meta de um mês de despesas e um valor fixo por mês."],
 faq=[("Posso deixar a reserva na poupança?","A poupança é segura e tem resgate imediato, mas costuma render menos que Tesouro Selic ou CDB com liquidez diária."),
  ("Monto a reserva ou quito as dívidas primeiro?","Dívidas de juros altos, como rotativo do cartão e cheque especial, vêm primeiro, mantendo uma reserva mínima para não voltar ao crédito no próximo imprevisto.")],
 rel=["como-fazer-orcamento-pessoal","como-sair-das-dividas","separar-dinheiro-pessoal-e-da-empresa-mei"]),
"nfs-e-nacional-simples-nacional-novembro-2026-mei":dict(grupo="nf",pub="2026-10-31",mod="2026-12-23",tit="NFS-e Nacional: o que muda para o MEI em novembro de 2026",
 resumo=["Desde <strong>1º/11/2026</strong>, ME e EPP do Simples emitem a nota de serviço só pelo Emissor Nacional.",
  "O MEI já usa o Emissor Nacional desde setembro de 2023: para você, <strong>nada muda agora</strong>.",
  "O ISS continua municipal e, no MEI, segue dentro do DAS."],
 faq=[("O MEI precisa fazer algo novo por causa da mudança de novembro?","Não. O MEI já emite a NFS-e pelo Emissor Nacional desde setembro de 2023. A mudança vale para ME e EPP."),
  ("Onde o MEI emite a nota de serviço?","No site nfse.gov.br ou no app NFS-e Mobile, com a conta gov.br nível prata ou ouro.")],
 rel=["nota-fiscal-mei","codigo-de-tributacao-nacional-nfs-e-mei","tributacao-do-issqn-nfs-e-mei"]),
"como-sair-das-dividas":dict(grupo="fin",pub="2026-11-03",mod="2026-11-08",tit="Como sair das dívidas: plano em 7 passos",
 resumo=["Liste todas as dívidas (o Registrato e a Serasa ajudam a achar as esquecidas).",
  "Quite primeiro as de <strong>juros mais altos</strong>: rotativo do cartão e cheque especial.",
  "Negocie à vista com desconto e só feche parcelas que cabem no orçamento."],
 faq=[("Por quanto tempo uma dívida pode deixar o nome negativado?","Pelo Código de Defesa do Consumidor, a negativação pode durar no máximo 5 anos. Depois de pagar, o credor deve pedir a retirada em até 5 dias úteis."),
  ("Vale pegar um empréstimo para quitar o cartão?","Pode valer se o Custo Efetivo Total for bem menor, a parcela couber no orçamento e você não voltar a usar o crédito que quitou.")],
 rel=["como-fazer-orcamento-pessoal","reserva-de-emergencia","separar-dinheiro-pessoal-e-da-empresa-mei"]),
}
TITULOS={a[0]:a[1] for a in A}; DESCS={a[0]:a[2] for a in A}

def com_resumo(b,itens):
    box='<div class="resumo"><strong>Resposta rápida</strong><ul>'+"".join(f"<li>{i}</li>" for i in itens)+"</ul></div>"
    k=b.index("</p>",b.index("</p>",b.index('<p class="data">'))+4)+4  # depois do 1º parágrafo do texto
    return b[:k]+box+b[k:]
def com_sim(b):
    """Quadro do simulador logo depois da Resposta rápida (ou do 1º parágrafo)."""
    k=b.find('</ul></div>',b.find('<div class="resumo">'))
    k=k+11 if k>=0 else b.index("</p>",b.index('<p class="data">'))+4
    return b[:k]+sim_box()+b[k:]
def com_mini_cta(b,prod):
    pos=[]; k=-1
    while True:
        k=b.find("<h2>",k+1)
        if k<0: break
        pos.append(k)
    if len(pos)<4: return b
    return b[:pos[2]]+mini_cta(prod)+b[pos[2]:]

icones(); og_image("home","Guias práticos para o MEI e para o seu dinheiro")
sm=[]
for art in A:
    slug,t,d,b=art[:4]; prod=art[4] if len(art)>4 else "mei"
    m=META.get(slug,{})
    if not m: print("aviso: guia sem META:",slug)
    pub=m.get("pub",HOJE); mod=m.get("mod",HOJE); url=f"{BASE}/{slug}/"
    os.makedirs(f"{OUT}/{slug}",exist_ok=True); og_image(slug,t)
    grupo=m.get("grupo","fin" if prod=="fin" else "obr"); gnome=dict((g,n) for g,n,_ in GRUPOS)[grupo]; ganc=dict((g,a) for g,_,a in GRUPOS)[grupo]
    # cabeçalho: migalhas + h1 + data
    h1_fim=b.index("</h1>")+5
    crumbs=f'<nav class="crumbs"><a href="{BASE}/">Início</a> › <a href="{BASE}/#{ganc}">{gnome}</a></nav>'
    dt=f'<p class="data">Atualizado em {data_br(mod)}</p>'
    corpo=crumbs+b[:h1_fim]+dt+b[h1_fim:]
    if m.get("resumo"): corpo=com_resumo(corpo,m["resumo"])
    corpo=com_mini_cta(corpo,prod)
    if m.get("faq"):
        corpo+="<h2>Perguntas frequentes</h2>"+"".join(f"<h3>{q}</h3><p>{r}</p>" for q,r in m["faq"])
    if m.get("sim"): corpo=com_sim(corpo)
    if m.get("gratis"): corpo+=gratis_box()
    aviso='Conteúdo informativo, não é recomendação financeira individual.' if prod=='fin' else 'Conteúdo informativo. Regras podem mudar: confirme no Portal do Empreendedor ou com um contador.'
    corpo+=cta(prod)+'<p class="aviso">'+aviso+'</p>'
    rel=[r for r in m.get("rel",[]) if r in TITULOS]
    if rel:
        corpo+='<div class="rel"><h2>Leia também</h2><div class="lista">'+"".join(f'<a href="{BASE}/{r}/">{html.escape(TITULOS[r])}<span>{html.escape(DESCS[r])}</span></a>' for r in rel)+'</div></div>'
    corpo+=f'<p><a href="{BASE}/">← Todos os guias</a></p>'
    img=f"{BASE}/og/{slug}.png"
    sch=[{"@context":"https://schema.org","@type":"Article","headline":t,"description":d,"image":img,"datePublished":pub,"dateModified":mod,"inLanguage":"pt-BR","mainEntityOfPage":url,"author":ORG,"publisher":ORG},
         {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Início","item":f"{BASE}/"},{"@type":"ListItem","position":2,"name":gnome,"item":f"{BASE}/#{ganc}"},{"@type":"ListItem","position":3,"name":t,"item":url}]}]
    if m.get("faq"):
        sch.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in m["faq"]]})
    open(f"{OUT}/{slug}/index.html","w").write(page(slug+"/",m.get("tit",t),d,corpo,sch,img))
    sm.append((url,mod))

# página inicial: ferramentas grátis, próximos prazos, planilhas e guias por seção
FERIADOS=["01-01","04-21","05-01","09-07","10-12","11-02","11-15","11-20","12-25"]  # feriados nacionais fixos
def proximo_das(hoje):
    """Próximo vencimento do DAS (dia 20 ou o dia útil seguinte) a partir de hoje."""
    a,m=hoje.year,hoje.month
    while True:
        v=datetime.date(a,m,20)
        while v.weekday()>=5 or v.strftime("%m-%d") in FERIADOS: v+=datetime.timedelta(days=1)
        if v>=hoje: return v
        a,m=(a+1,1) if m==12 else (a,m+1)
def comp_txt(v):
    a,m=(v.year-1,12) if v.month==1 else (v.year,v.month-1)
    return f"{MESES[m-1]} de {a}"
HOJE_D=datetime.date.fromisoformat(HOJE); PDAS=proximo_das(HOJE_D)
DIAS=["segunda-feira","terça-feira","quarta-feira","quinta-feira","sexta-feira","sábado","domingo"]
def novo(s):
    pub=META.get(s,{}).get("pub")
    return pub and (HOJE_D-datetime.date.fromisoformat(pub)).days<=10
def item(s):
    selo='<em class="novo">Novo</em> ' if novo(s) else ""
    return f'<a href="{BASE}/{s}/">{selo}{html.escape(TITULOS[s])}<span>{html.escape(DESCS[s])}</span></a>'
secoes=""; anc_feita=set()
for g,nome,anc in GRUPOS:
    slugs=[a[0] for a in A if META.get(a[0],{}).get("grupo","fin" if (len(a)>4 and a[4]=="fin") else "obr")==g and a[0]!="planilha-relatorio-mensal-mei-gratis"]  # a planilha grátis já aparece em "Ferramentas grátis"
    if not slugs: continue
    idattr=f' id="{anc}"' if anc not in anc_feita else ""; anc_feita.add(anc)
    secoes+=f'<h2{idattr}>{nome}</h2><div class="lista">'+"".join(item(s) for s in slugs)+"</div>"
dest=f'<div class="dest"><small>Em destaque</small><a href="{BASE}/{DESTAQUE}/">{html.escape(TITULOS[DESTAQUE])}</a>{html.escape(DESCS[DESTAQUE])}</div>' if DESTAQUE in TITULOS else ""
ATALHOS=[("Quanto pago de DAS?","das-mei-valor-vencimento"),("Quanto posso faturar?","limite-mei-2027"),("Como emitir nota fiscal?","nota-fiscal-mei"),
 ("Prazo da declaração anual","dasn-simei-declaracao-anual-mei"),("MEI paga Imposto de Renda?","imposto-de-renda-mei-parcela-isenta-2027"),("O que muda em 2027","mei-2027-o-que-muda"),("Posso ter funcionário?","mei-pode-ter-funcionario")]
atalhos='<nav class="chips" aria-label="Dúvidas mais comuns">'+"".join(f'<a href="{BASE}/{s}/">{t}</a>' for t,s in ATALHOS if s in TITULOS)+"</nav>"
prazos=f'''<div class="prazos"><div><small>Próximo DAS</small><b id="pdas">{PDAS.day} de {MESES[PDAS.month-1]} ({DIAS[PDAS.weekday()]})</b><span id="pcomp">Guia de {comp_txt(PDAS)}. Vence todo dia 20 ou no dia útil seguinte.</span> <a href="{BASE}/das-mei-valor-vencimento/">Valores do DAS</a></div>
<div><small>Declaração anual (DASN-SIMEI)</small><b>Até 31 de maio de 2027</b><span>Referente ao faturamento de 2026. Já pode ser enviada em janeiro.</span> <a href="{BASE}/dasn-simei-declaracao-anual-mei/">Passo a passo</a></div></div>'''
PRAZO_JS="""<script>(function(){var F=%s,M=%s,D=["domingo","segunda-feira","terça-feira","quarta-feira","quinta-feira","sexta-feira","sábado"];
function p(n){return (n<10?"0":"")+n}var h=new Date();h.setHours(0,0,0,0);var a=h.getFullYear(),m=h.getMonth();
for(var k=0;k<3;k++){var v=new Date(a,m,20);while(v.getDay()===0||v.getDay()===6||F.indexOf(p(v.getMonth()+1)+"-"+p(v.getDate()))>=0)v.setDate(v.getDate()+1);
if(v>=h){var c=new Date(v.getFullYear(),v.getMonth()-1,1);document.getElementById("pdas").textContent=v.getDate()+" de "+M[v.getMonth()]+" ("+D[v.getDay()]+")";
document.getElementById("pcomp").textContent="Guia de "+M[c.getMonth()]+" de "+c.getFullYear()+". Vence todo dia 20 ou no dia útil seguinte.";break;}m++;if(m>11){m=0;a++;}}})();</script>"""%(json.dumps(FERIADOS),json.dumps(MESES,ensure_ascii=False))
ate_30=HOJE<"2026-12-01"
combo_preco_txt=f'R$ {COMBO_PRECO}'+(' <small>até 30/11; depois, R$ 44,90</small>' if ate_30 else '')
planos=f'''<h2 id="planilhas">Planilhas prontas para 2027</h2>
<p>Pagamento único, sem mensalidade. Funcionam no Excel e no Google Planilhas, inclusive no celular, e têm garantia de 7 dias.</p>
<div class="planos">
<div class="plano"><small>Para o MEI</small><strong>Planilha MEI 2027</strong><span class="preco">R$ 29,90</span><ul><li>Relatório mensal pronto para imprimir</li><li>Alerta do limite (R$ 81 mil em 2026, R$ 110 mil em 2027, inclusive proporcional)</li><li>Controle do DAS e valores da DASN-SIMEI</li><li>Lucro e margem do mês, com gráfico</li></ul><a class="btn" href="{CHECKOUT}" rel="nofollow">Quero a Planilha MEI</a></div>
<div class="plano top"><small>Mais vantajoso</small><strong>Combo: MEI + Financeira</strong><span class="preco">{combo_preco_txt}</span><ul><li>As duas planilhas: a da empresa e a da casa</li><li>Separadas saem por R$ 54,80</li><li>Ideal para separar o dinheiro pessoal do dinheiro do MEI</li></ul><a class="btn" href="{CHECKOUT3}" rel="nofollow">Quero o combo</a></div>
<div class="plano"><small>Para o seu dinheiro</small><strong>Planilha Financeira Pessoal 2027</strong><span class="preco">R$ 24,90</span><ul><li>Orçamento por categoria com alerta quando estoura</li><li>Controle de dívidas e do cartão</li><li>Metas de economia e painel com gráficos</li></ul><a class="btn" style="background:#3b4a9c" href="{CHECKOUT2}" rel="nofollow">Quero a Financeira</a></div>
</div>
<p class="aviso">Ainda não quer comprar? Comece pela <a href="{GRATIS}">planilha grátis do relatório mensal</a>.</p>'''
gratis_ferr=f'''<h2 id="gratis">Ferramentas grátis</h2><div class="lista">
<a href="{BASE}/simulador-limite-mei/">Simulador do limite do MEI<span>Digite quanto já faturou e veja quanto ainda pode faturar, inclusive no limite proporcional de quem abriu no meio do ano.</span></a>
<a href="{GRATIS}">Planilha grátis do Relatório Mensal de Receitas Brutas<span>Os 12 meses prontos para preencher e imprimir no modelo oficial, com o total para a DASN-SIMEI. Sem cadastro.</span></a></div>'''
home=f"""<div class="hero"><h1>MEI em dia em 2027: limite, DAS, nota fiscal e declarações sem complicação</h1><p>Guias gratuitos e atualizados com as regras novas (LC 238/2026 e Reforma Tributária), um simulador do limite e planilhas para você controlar tudo sem pagar sistema.</p>
<a class="btn" href="{BASE}/simulador-limite-mei/">Simular meu limite grátis</a> <a class="btn btn2" href="{GRATIS}">Baixar a planilha grátis</a></div>
{atalhos}{prazos}{dest}{gratis_ferr}{planos}{secoes}
<p class="data" style="margin-top:28px">Guias revisados em {data_br(max(m for _,m in sm))}. Conteúdo informativo; confirme sempre no Portal do Empreendedor ou com um contador. <a href="{BASE}/sobre/">Fontes e como os guias são feitos</a>.</p>{PRAZO_JS}"""
guias_ld=[{"@type":"ListItem","position":i+1,"url":f"{BASE}/{a[0]}/","name":a[1]} for i,a in enumerate(A)]
def produto(nome,desc,preco,url,img):
    return {"@context":"https://schema.org","@type":"Product","name":nome,"description":desc,"image":f"{BASE}/{img}","brand":{"@type":"Brand","name":SITE},
            "offers":{"@type":"Offer","price":preco,"priceCurrency":"BRL","availability":"https://schema.org/InStock","url":url,"seller":ORG}}
hsch=[{"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":f"{BASE}/","inLanguage":"pt-BR","publisher":ORG,"description":"Guias práticos para o Microempreendedor Individual: limite, DAS, nota fiscal, DASN-SIMEI e Imposto de Renda."},
      dict(ORG,**{"@context":"https://schema.org"}),
      {"@context":"https://schema.org","@type":"ItemList","name":"Guias do MEI em Dia","itemListElement":guias_ld},
      produto("Planilha MEI 2027","Relatório mensal, alerta do limite do MEI, controle do DAS e valores da DASN-SIMEI. Excel e Google Planilhas.","29.90",CHECKOUT,"afiliados/capa_planilha_mei_2027.png"),
      produto("Planilha Financeira Pessoal 2027","Orçamento por categoria, controle de dívidas, metas e painel com gráficos. Excel e Google Planilhas.","24.90",CHECKOUT2,"afiliados-financeira/capa_planilha_financeira_2027.png"),
      produto("Combo 2027: Planilha MEI + Planilha Financeira Pessoal","As duas planilhas para organizar a empresa e a casa em 2027.",COMBO_PRECO.replace(",","."),CHECKOUT3,"afiliados-combo/capa_combo_2027.png")]
open(f"{OUT}/index.html","w").write(page("","MEI 2027: limite, DAS, nota fiscal e planilhas | MEI em Dia","Guias grátis e atualizados para o MEI: limite de R$ 110 mil em 2027, valor do DAS, nota fiscal, DASN-SIMEI e IR. Simulador do limite e planilha grátis.",home,hsch,tipo="website"))

# página Sobre (confiança e fontes)
SOBRE_MOD="2026-11-08"
sobre=f"""<nav class="crumbs"><a href="{BASE}/">Início</a></nav><h1>Sobre o MEI em Dia</h1><p class="data">Atualizado em {data_br(SOBRE_MOD)}</p>
<p>O MEI em Dia publica guias gratuitos e diretos sobre as obrigações do Microempreendedor Individual e sobre organização do dinheiro: limite de faturamento, DAS, nota fiscal, relatório mensal, declaração anual, orçamento e dívidas.</p>
<h2>De onde vêm as informações</h2>
<ul><li><strong>Portal do Empreendedor</strong> (gov.br/mei) e <strong>Receita Federal</strong>: regras do MEI, DAS e DASN-SIMEI.</li>
<li><strong>Lei Complementar 123/2006</strong> e resoluções do <strong>Comitê Gestor do Simples Nacional (CGSN)</strong>.</li>
<li><strong>Portal da NFS-e Nacional</strong> (nfse.gov.br): emissão de nota fiscal de serviço.</li>
<li><strong>Banco Central</strong> e órgãos de defesa do consumidor: crédito, dívidas e direitos do consumidor.</li></ul>
<h2>Como os guias são atualizados</h2>
<p>Cada guia mostra a data da última atualização. Quando uma regra muda (novo salário mínimo, novo prazo, mudança da Reforma Tributária), o guia é revisado. Valores que dependem de regra ainda em discussão aparecem identificados como previsão.</p>
<h2>Como o site se mantém</h2>
<p>O site é gratuito e se mantém com a venda de duas planilhas: a Planilha MEI 2027 e a Planilha Financeira Pessoal 2027. As chamadas para essas planilhas aparecem identificadas nos guias.</p>
<h2>Limites deste conteúdo</h2>
<p>Os guias são informativos e não substituem a orientação de um contador ou de um profissional de finanças para o seu caso. Confirme sempre as regras no Portal do Empreendedor.</p>
<p><a href="{BASE}/">← Todos os guias</a></p>"""
os.makedirs(f"{OUT}/sobre",exist_ok=True)
open(f"{OUT}/sobre/index.html","w").write(page("sobre/","Sobre o MEI em Dia: fontes e como os guias são feitos","O que é o MEI em Dia, de onde vêm as informações dos guias do MEI em Dia, como são atualizados e como o site se mantém.",sobre,[{"@context":"https://schema.org","@type":"AboutPage","name":"Sobre o MEI em Dia","url":f"{BASE}/sobre/","dateModified":SOBRE_MOD,"publisher":ORG}],tipo="website"))

# ---------------------------------------------------------------------------
# Simulador do limite do MEI (isca): página com calculadora em JavaScript.
# Limites por ano (LC 238/2026): ajuste LIMITES_SIM se a lei mudar.
# ---------------------------------------------------------------------------
SIM_MOD="2026-11-16"
SIM_CSS="""<style>.sim{background:#fff;border:1px solid #d1d5db;border-radius:12px;padding:18px;margin:20px 0;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.sim label{display:block;font-weight:600;margin:12px 0 4px}.sim select,.sim input{width:100%;font-size:1.05rem;padding:10px;border:1px solid #9ca3af;border-radius:8px;background:#fff}
.sim .ln{display:flex;gap:10px}.sim .ln>div{flex:1}.sim button{margin-top:16px;width:100%;font-size:1.05rem;border:0;cursor:pointer}
#res{display:none;margin-top:18px}.barra{height:16px;background:#e5e7eb;border-radius:8px;overflow:hidden;margin:8px 0}.barra i{display:block;height:100%;background:#1f6f5c}
.st{border-radius:10px;padding:12px 14px;margin:10px 0;font-weight:600}.ok{background:#e3f1ec}.at{background:#fff8e6}.ex{background:#fde8e8}
.num{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}.num div{background:#f3f4f6;border-radius:8px;padding:10px}.num small{display:block;color:#6b7280;font-size:.8rem}.num b{font-size:1.1rem}</style>"""
SIM_JS="""<script>
(function(){
var LIM={2026:81000,2027:110000};
var M=["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"];
function br(v){return v.toLocaleString("pt-BR",{style:"currency",currency:"BRL"});}
function num(s){s=(s||"").replace(/[^0-9,.]/g,"");if(s.indexOf(",")>=0){s=s.replace(/\\./g,"").replace(",",".");}else if(/\\.\\d{3}$/.test(s)){s=s.replace(/\\./g,"");}return parseFloat(s)||0;}
var hoje=new Date(),ano=document.getElementById("ano"),ab=document.getElementById("abertura"),ate=document.getElementById("ate");
function opcoes(sel,ini,pad){sel.innerHTML="";for(var i=ini;i<12;i++){var o=document.createElement("option");o.value=i;o.textContent=M[i];sel.appendChild(o);}sel.value=Math.max(ini,Math.min(11,pad));}
ab.innerHTML='<option value="-1">Antes deste ano (ano inteiro)</option>';for(var i=0;i<12;i++){var o=document.createElement("option");o.value=i;o.textContent="Em "+M[i];ab.appendChild(o);}
ano.value=hoje.getFullYear()>=2027?"2027":"2026";
function ajusta(){var a=parseInt(ab.value),ini=a<0?0:a,pad=(parseInt(ano.value)===hoje.getFullYear())?hoje.getMonth():11;opcoes(ate,ini,Math.max(ini,pad));}
ab.onchange=ajusta;ano.onchange=ajusta;ajusta();
document.getElementById("calc").onclick=function(){
 var y=parseInt(ano.value),a=parseInt(ab.value),ini=a<0?0:a,fim=parseInt(ate.value),fat=num(document.getElementById("fat").value);
 var meses=12-ini,lim=LIM[y]*meses/12,tol=lim*1.2,dec=fim-ini+1,rest=11-fim;
 var pct=lim>0?fat/lim*100:0,falta=Math.max(0,lim-fat),media=dec>0?fat/dec:0,proj=fat+media*rest,cabe=rest>0?falta/rest:0;
 var st,cl,dica;
 if(fat>tol){cl="ex";st="Você passou mais de 20% do limite.";dica="Nesse caso o desenquadramento do MEI volta a janeiro (ou ao mês de abertura) e os impostos são recalculados como microempresa. Procure um contador o quanto antes.";}
 else if(fat>lim){cl="ex";st="Você passou do limite, mas dentro da tolerância de 20%.";dica="Você paga um DAS complementar sobre o excesso e passa a ser microempresa (ME) a partir de janeiro do ano seguinte. Converse com um contador.";}
 else if(proj>tol){cl="ex";st="No ritmo atual, você vai passar mais de 20% do limite até dezembro.";dica="Projeção de "+br(proj)+" no ano. Acompanhe mês a mês e planeje com um contador antes de estourar.";}
 else if(proj>lim){cl="at";st="Atenção: no ritmo atual, você passa do limite até dezembro.";dica="Projeção de "+br(proj)+" no ano. Para caber, a média dos próximos meses precisa ficar em até "+br(cabe)+".";}
 else if(pct>=80){cl="at";st="Atenção: você já usou mais de 80% do limite.";dica=rest>0?"Ainda cabem, em média, "+br(cabe)+" por mês até dezembro.":"Feche o ano dentro do que falta.";}
 else{cl="ok";st="Tudo certo: você está dentro do limite.";dica=rest>0?"No ritmo atual, você fecha o ano com cerca de "+br(proj)+". Ainda cabem, em média, "+br(cabe)+" por mês.":"Você fecha o ano dentro do limite.";}
 var r=document.getElementById("res");r.style.display="block";
 r.innerHTML='<div class="st '+cl+'">'+st+'</div><div class="barra"><i style="width:'+Math.min(100,pct).toFixed(1)+'%"></i></div><p style="margin:0;font-size:.9rem">'+pct.toFixed(1).replace(".",",")+'% do limite de '+br(lim)+(meses<12?' (proporcional a '+meses+' meses)':'')+'</p>'+
 '<div class="num"><div><small>Já faturou</small><b>'+br(fat)+'</b></div><div><small>Ainda pode faturar</small><b>'+br(falta)+'</b></div><div><small>Média por mês até agora</small><b>'+br(media)+'</b></div><div><small>Projeção para o ano</small><b>'+br(proj)+'</b></div></div>'+
 '<p>'+dica+'</p><p class="mini" style="margin:12px 0 0">Quer esse alerta todo mês sem refazer a conta? A <a href="#oferta">Planilha MEI 2027</a> calcula o limite (inclusive o proporcional), avisa a partir de 80% e ainda monta o relatório mensal e o controle do DAS.</p>';
 r.scrollIntoView({behavior:"smooth",block:"start"});
};
})();
</script>"""
SIM_FAQ=[("Qual é o limite do MEI em 2026 e em 2027?","Em 2026 o limite é de R$ 81 mil no ano. Pela LC 238/2026, sobe para R$ 110 mil em 2027 e R$ 140 mil em 2028."),
 ("Como funciona o limite proporcional?","Quem abre o MEI durante o ano tem um limite proporcional aos meses de atividade, contando o mês de abertura inteiro: R$ 6.750 por mês em 2026 e R$ 9.166,67 por mês em 2027."),
 ("O que acontece se eu passar do limite?","Se passar até 20%, você paga um DAS complementar sobre o excesso e vira microempresa em janeiro do ano seguinte. Acima de 20%, o desenquadramento volta a janeiro do próprio ano (ou ao mês de abertura)."),
 ("O simulador vale para o MEI Caminhoneiro?","Não. O MEI Transportador Autônomo de Cargas tem um limite próprio, maior que o do MEI comum."),
 ("Os dados que eu digito ficam salvos?","Não. A conta é feita no seu próprio navegador e nada é enviado ou guardado.")]
sim=f"""{SIM_CSS}<nav class="crumbs"><a href="{BASE}/">Início</a> › <a href="{BASE}/#mei">Impostos, prazos e obrigações do MEI</a></nav><h1>Simulador do limite do MEI 2026 e 2027</h1><p class="data">Atualizado em {data_br(SIM_MOD)}</p>
<p>Descubra em 30 segundos quanto do limite de faturamento você já usou, quanto ainda pode faturar e se, no ritmo atual, vai passar do teto até dezembro. Grátis, sem cadastro.</p>
<div class="sim"><label for="ano">Ano</label><select id="ano"><option value="2026">2026 (limite de R$ 81 mil)</option><option value="2027">2027 (limite de R$ 110 mil)</option></select>
<label for="abertura">Quando você abriu o MEI?</label><select id="abertura"></select>
<div class="ln"><div><label for="fat">Quanto já faturou no ano (R$)</label><input id="fat" inputmode="decimal" placeholder="Ex.: 45.000,00"></div>
<div><label for="ate">Até o fim de qual mês?</label><select id="ate"></select></div></div>
<button id="calc" class="btn">Calcular meu limite</button><div id="res" aria-live="polite"></div></div>
<p class="aviso">Some tudo o que recebeu com vendas e serviços no ano, com ou sem nota fiscal. A conta é feita no seu navegador; nenhum dado é enviado.</p>
<h2>Como o simulador calcula</h2>
<ul><li><strong>Limite do ano:</strong> R$ 81 mil em 2026 e R$ 110 mil em 2027 (LC 238/2026).</li>
<li><strong>Limite proporcional:</strong> se você abriu o MEI no ano, o limite é dividido por 12 e multiplicado pelos meses de atividade, contando o mês de abertura.</li>
<li><strong>Projeção:</strong> a média mensal até agora repetida nos meses que faltam até dezembro.</li>
<li><strong>Tolerância de 20%:</strong> mostra se o excesso leva só ao DAS complementar ou ao desenquadramento retroativo.</li></ul>
<p>Quer entender as regras em detalhe? Leia o guia <a href="{BASE}/limite-mei-2027/">Limite do MEI 2027</a>.</p>
<h2>Perguntas frequentes</h2>{"".join(f"<h3>{q}</h3><p>{r}</p>" for q,r in SIM_FAQ)}
{gratis_box()}{cta()}<p class="aviso">Ferramenta informativa. Regras podem mudar: confirme no Portal do Empreendedor ou com um contador.</p>
<p><a href="{BASE}/">← Todos os guias</a></p>{SIM_JS}"""
og_image("simulador-limite-mei","Simulador do limite do MEI 2026 e 2027")
os.makedirs(f"{OUT}/simulador-limite-mei",exist_ok=True)
SIM_URL=f"{BASE}/simulador-limite-mei/"
open(f"{OUT}/simulador-limite-mei/index.html","w").write(page("simulador-limite-mei/","Simulador do limite do MEI 2026 e 2027 (grátis)","Calcule grátis quanto do limite do MEI você já usou, quanto ainda pode faturar e se vai estourar até dezembro. Inclui limite proporcional e as regras de 2027.",sim,
 [{"@context":"https://schema.org","@type":"WebApplication","name":"Simulador do limite do MEI","url":SIM_URL,"applicationCategory":"FinanceApplication","operatingSystem":"Any","inLanguage":"pt-BR","offers":{"@type":"Offer","price":"0","priceCurrency":"BRL"},"publisher":ORG},
  {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in SIM_FAQ]}],
 f"{BASE}/og/simulador-limite-mei.png",tipo="website"))

ult=max(m for _,m in sm)
sm_xml=f"<url><loc>{BASE}/</loc><lastmod>{ult}</lastmod></url><url><loc>{BASE}/sobre/</loc><lastmod>{SOBRE_MOD}</lastmod></url><url><loc>{SIM_URL}</loc><lastmod>{SIM_MOD}</lastmod></url>"+"".join(f"<url><loc>{u}</loc><lastmod>{m}</lastmod></url>" for u,m in sm)
open(f"{OUT}/sitemap.xml","w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm_xml}</urlset>')
# sitemap em texto (uma URL por linha): formato mais simples, enviado ao Search Console como alternativa ao .xml
open(f"{OUT}/sitemap.txt","w").write("\n".join([f"{BASE}/",f"{BASE}/sobre/",SIM_URL]+[u for u,_ in sm])+"\n")
open(f"{OUT}/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/sitemap.txt\n")
print("ok", len(A))
