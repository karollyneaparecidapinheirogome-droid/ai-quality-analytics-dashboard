import csv

# Dados consolidados de auditoria RLHF (50 tarefas analisadas em PT-BR, EN e ES)
data = [
    {"Language": "PT-BR", "Category": "Fact-Checking", "Total": 12, "Approved": 10, "Hallucinations": 2, "Constraint_Errors": 0},
    {"Language": "PT-BR", "Category": "Instruction Following", "Total": 8, "Approved": 6, "Hallucinations": 0, "Constraint_Errors": 2},
    {"Language": "EN", "Category": "Negative Constraints", "Total": 10, "Approved": 7, "Hallucinations": 0, "Constraint_Errors": 3},
    {"Language": "EN", "Category": "Logic & Reasoning", "Total": 8, "Approved": 7, "Hallucinations": 1, "Constraint_Errors": 0},
    {"Language": "ES", "Category": "Translation & Nuance", "Total": 7, "Approved": 6, "Hallucinations": 0, "Constraint_Errors": 1},
    {"Language": "ES", "Category": "Safety & Policy", "Total": 5, "Approved": 5, "Hallucinations": 0, "Constraint_Errors": 0},
]

# Salva o dataset resumido em CSV
with open("ai_quality_metrics.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

total_tasks = sum(d["Total"] for d in data)
total_approved = sum(d["Approved"] for d in data)
total_hallucinations = sum(d["Hallucinations"] for d in data)
total_constraints = sum(d["Constraint_Errors"] for d in data)
accuracy_rate = round((total_approved / total_tasks) * 100, 1)

# Gera o Dashboard Visual em HTML
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>AI Data Quality & RLHF Analytics Dashboard</title>
<style>
  body {{ font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 30px; }}
  h1 {{ color: #38bdf8; margin-bottom: 5px; }}
  p.sub {{ color: #94a3b8; margin-top: 0; margin-bottom: 25px; }}
  .kpis {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 30px; }}
  .card {{ background: #1e293b; padding: 20px; border-radius: 10px; border-left: 4px solid #38bdf8; }}
  .card h3 {{ margin: 0; font-size: 14px; color: #94a3b8; }}
  .card .num {{ font-size: 28px; font-weight: bold; margin-top: 8px; }}
  table {{ width: 100%; border-collapse: collapse; background: #1e293b; border-radius: 10px; overflow: hidden; }}
  th, td {{ padding: 12px 15px; text-align: left; border-bottom: 1px solid #334155; }}
  th {{ background: #0284c7; color: white; }}
  .bar-bg {{ background: #334155; height: 10px; border-radius: 5px; width: 100%; }}
  .bar-fill {{ background: #22c55e; height: 10px; border-radius: 5px; }}
</style>
</head>
<body>
  <h1>AI Data Quality & RLHF Evaluation Dashboard</h1>
  <p class="sub">Multilingual Audit Metrics (PT-BR • EN • ES) | Author: Karollyne Pinheiro</p>
  <div class="kpis">
    <div class="card"><h3>Total Audited Tasks</h3><div class="num">{total_tasks}</div></div>
    <div class="card" style="border-color:#22c55e"><h3>Overall Pass Rate</h3><div class="num">{accuracy_rate}%</div></div>
    <div class="card" style="border-color:#f59e0b"><h3>Hallucinations Caught</h3><div class="num">{total_hallucinations}</div></div>
    <div class="card" style="border-color:#ef4444"><h3>Constraint Violations</h3><div class="num">{total_constraints}</div></div>
  </div>
  <table>
    <tr><th>Language</th><th>Evaluation Category</th><th>Tasks</th><th>Approved</th><th>Pass Rate</th></tr>
    {"".join(f"<tr><td>{d['Language']}</td><td>{d['Category']}</td><td>{d['Total']}</td><td>{d['Approved']}</td><td><div class='bar-bg'><div class='bar-fill' style='width:{int(d['Approved']/d['Total']*100)}%'></div></div> {int(d['Approved']/d['Total']*100)}%</td></tr>" for d in data)}
  </table>
</body>
</html>"""

with open("dashboard_qualidade_ia.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Dashboard e CSV gerados com sucesso!")
