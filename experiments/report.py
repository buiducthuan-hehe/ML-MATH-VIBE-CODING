"""Generate a standalone visual evidence report from fresh Python experiments."""
import base64, html, json
from pathlib import Path
from datetime import datetime
import numpy as np
from experiments import evidence
from flow.pilot.pilot import run as pilot
from web.app import run, CASES, clean

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'outputs'

def esc(x): return html.escape(str(x))
def fmt(x):
    if isinstance(x, bool): return 'Đúng' if x else 'Sai'
    if isinstance(x, (float,int)):
        if x == 0: return '0'
        return f'{x:.4g}' if abs(x)<.001 or abs(x)>=100000 else f'{x:,.5f}'.rstrip('0').rstrip('.') if isinstance(x,float) else f'{x:,}'
    return str(x)
def val(x):
    if isinstance(x, list):
        rows=x if x and isinstance(x[0],list) else [x]
        return '<div class="matrix"><table>'+''.join('<tr>'+''.join('<td>'+esc(fmt(v))+'</td>' for v in r)+'</tr>' for r in rows)+'</table></div>'
    return '<strong>'+esc(fmt(x))+'</strong>'
def table(headers, rows):
    return '<div class="scroll"><table class="data"><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(fmt(v))+'</td>' for v in row)+'</tr>' for row in rows)+'</tbody></table></div>'
def compare(title,r):
    p=r['passed'];return f'<article class="check"><h3>{esc(title)} <span class="status {"ok" if p else "bad"}">{"PASS" if p else "FAIL"}</span></h3><div class="two"><div><small>Kết quả tự cài</small>{val(r["actual"])}</div><div><small>Đáp án độc lập</small>{val(r["oracle"])}</div></div><p>Sai số tuyệt đối lớn nhất: <b>{esc(fmt(r["max_error"]))}</b></p></article>'
def plot(name,caption):
    img=base64.b64encode((OUT/'evidence'/name).read_bytes()).decode()
    return f'<figure><img src="data:image/png;base64,{img}" alt="{esc(caption)}"><figcaption>{esc(caption)}</figcaption></figure>'
def section(id,title,desc,body):return f'<section id="{id}"><div class="eyebrow">{id.upper()}</div><h2>{esc(title)}</h2><p class="lead">{esc(desc)}</p>{body}</section>'
def cards(items):return '<div class="metrics">'+''.join(f'<div><small>{esc(k)}</small><strong>{esc(fmt(v))}</strong></div>' for k,v in items)+'</div>'
def main():
    OUT.mkdir(exist_ok=True)
    p=clean(pilot()); (OUT/'pilot.json').write_text(json.dumps(p,indent=2),encoding='utf-8')
    e=evidence.run(); (OUT/'evidence'/'results.json').write_text(json.dumps(e,indent=2,ensure_ascii=False),encoding='utf-8')
    parts=[]
    steps=[]
    for i,row in enumerate(p['A']):
        for j in range(len(p['B'][0])):
            expr=' + '.join(f'({row[k]} × {p["B"][k][j]})' for k in range(len(row)))
            steps.append([f'C[{i+1},{j+1}]',expr,p['actual'][i][j]])
    parts.append(section('pilot','Phần A · Pilot nhân ma trận','Đặc tả → oracle tính tay → thuật toán → kiểm chứng.', '<div class="equation"><div><small>Ma trận A</small>'+val(p['A'])+'</div><b>×</b><div><small>Ma trận B</small>'+val(p['B'])+'</div><b>=</b><div><small>Kết quả C</small>'+val(p['actual'])+'</div></div>'+table(['Ô kết quả','Công thức tính','Giá trị'],steps)+compare('Đối chiếu với tính tay',evidence.verify(p['actual'],p['manual_oracle']))+cards([('Sai kích thước bị từ chối',p['invalid_shape_rejected'])])+'<p>Hàm pilot cũng đối chiếu với NumPy bằng assert. Pilot thực hiện sau mã nền; không phải bằng chứng đã làm phần A trước phần B.</p>'))
    specs=[('1','Ma trận và định thức','Ma trận tam giác 4×4 có đường chéo 2, 3, 4, 5; hồi quy y = 1 + 2x trên x = 1, 2, 3, 4.','Định thức và hạng','Hệ số hồi quy',['near_singular'], [('ch1_benchmark.png','Thời gian chạy Laplace và khử hàng theo kích thước ma trận (thang log).')]),('2','Không gian vector','Trực chuẩn hóa ba vector trong R⁴; PCA trên bốn điểm (1,2), (2,4), (3,6), (4,8).','QᵀQ so với ma trận đơn vị','Trị riêng hiệp phương sai',['span','kernel','diagonal_power'],[('ch2_unit_balls.png','Biên hình cầu đơn vị của chuẩn L1, L2, L4 và L∞.')]),('3','Giải tích ma trận','f(x,y) = exp(x) + y³ tại (0.4, 0.6); kiểm tra đạo hàm và gradient hàm mất mát hồi quy.','Hessian','Gradient hồi quy',['chain','product'],[('ch3_delta.png','Sai số sai phân tiến và trung tâm theo delta.'),('ch3_taylor.png','Sai số xấp xỉ Taylor bậc 1 và 2 khi tiến gần tâm.')]),('4','Tổ hợp và xác suất','Hai nguồn có tỷ lệ 0.4 và 0.6, xác suất sự kiện 0.1 và 0.2. Mô phỏng với seed 42.','Xác suất hậu nghiệm Bayes','Xác suất lớp Naive Bayes',['monte_carlo'],[('ch4_clt.png','Histogram trung bình của 10.000 mẫu, mỗi mẫu 30 quan sát phân phối mũ; đối chiếu đường chuẩn.')]),('5','Tối ưu hóa','Tối ưu hàm f(x,y)=x²+3y² từ (4,-3); kiểm tra quy hoạch tuyến tính và Logistic Regression.','Nghiệm quy hoạch tuyến tính','Trọng số Logistic Regression',['lagrange','slide_transport'],[('ch5_contours.png','Đường đồng mức và quỹ đạo của năm phương pháp tối ưu.')]),('6','Phương pháp ước lượng','Dữ liệu [2,3,4,5,6,7,8]; hồi quy y=1+2x; mô phỏng 10.000 mẫu kích thước 30.','Trung bình mẫu','Hệ số OLS',['mle_numeric'],[('ch6_map.png','MAP với tiên nghiệm Beta(2,2), so với MLE 0.7 khi kích thước mẫu tăng.')])]
    labels={'near_singular':'Tích A A⁻¹ gần suy biến','span':'Không gian sinh được bảo toàn','kernel':'Kiểm tra không gian nhân','diagonal_power':'Lũy thừa qua chéo hóa','chain':'Quy tắc chuỗi','product':'Quy tắc tích','monte_carlo':'Monte Carlo so với Bayes','lagrange':'Nghiệm Lagrange','slide_transport':'Chi phí vận tải','mle_numeric':'MLE so với tối ưu số'}
    for id,title,desc,basic,ml,extras,plots in specs:
        r=e[id];body=compare('Bài cơ bản · '+basic,r['basic'])+compare('Ứng dụng ML · '+ml,r['ml'])
        body+=''.join(plot(*q) for q in plots)
        if id=='1':body+=table(['Kích thước','Laplace (s)','Khử hàng (s)'],[[i+2,*v] for i,v in enumerate(r['benchmark'])])+cards([('Số điều kiện ma trận gần suy biến',r['condition'])])
        if id=='5':body+=table(['Phương pháp','Số vòng lặp','Loss cuối'],[[k,v['iterations'],v['loss']] for k,v in r['methods'].items()])+'<p>Số vòng lặp không tự chứng minh hội tụ; phương pháp bước giảm dần có thể chạm giới hạn vòng lặp.</p>'
        if id=='6':body+=table(['Khoảng tin cậy (mức danh nghĩa 95%)','Độ phủ thực nghiệm (%)'],[[k,100*v] for k,v in r['coverage'].items()])+'<p>Độ phủ là tỷ lệ khoảng chứa tham số thật, không phải accuracy. Khoảng Wald có thể thấp hơn 95%.</p>'
        body+='<details><summary>Kiểm chứng bổ sung</summary>'+''.join(compare(labels[k],r[k]) for k in extras)+'</details>'
        parts.append(section('ch'+id,'Chương '+id+' · '+title,desc,body))
    t=clean(run('5a',CASES['5a'][1]))['results']['Vận tải'];v=t['verification']; rows=[]
    for i,row in enumerate(t['plan']):
        for j,x in enumerate(row): rows.append([f'Kho {i+1}',f'Điểm {j+1}' if j<2 else 'Thu giả',x,t['balanced_cost'][i][j],t['route_cost'][i][j]])
    parts.append(section('5a','Ví dụ thầy · Bài toán vận tải','Tổng cung 1.800, tổng cầu 1.400; thêm điểm thu giả 400. Chi phí theo nghìn đồng/cuốn.',cards([('Loại bài toán',t['kind']),('Tổng chi phí (nghìn đồng)',t['total_cost']),('Sai số ràng buộc',v['constraint_error']),('Khoảng cách đối ngẫu',v['dual_gap'])])+table(['Kho','Điểm nhận','Lượng','Đơn giá','Chi phí'],rows)+'<h3>Ma trận phương án</h3>'+val(t['plan'])+'<p>Tổng hàng từng kho: '+esc(t['row_totals'])+' · Tổng hàng từng điểm nhận: '+esc(t['column_totals'])+'</p>'))
    q=clean(run('5b',CASES['5b'][1]))['results']['Quy hoạch toàn phương'];vs=q['vertices']; a=q['point'];b=q['nearest']; poly=' '.join(f'{80+100*x},{320-100*y}' for x,y in vs); ax,ay=80+100*a[0],320-100*a[1];bx,by=80+100*b[0],320-100*b[1]
    svg=f'<svg viewBox="0 0 460 360" role="img" aria-label="Đa giác và đường ngắn nhất"><rect width="460" height="360" fill="#f3f7fb" rx="12"/><polygon points="{poly}" fill="#a8ddd5" stroke="#087f82" stroke-width="2"/><line x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" stroke="#e28a26" stroke-width="3" stroke-dasharray="7 5"/><circle cx="{ax}" cy="{ay}" r="7" fill="#e05b52"/><circle cx="{bx}" cy="{by}" r="7" fill="#087f82"/><text x="{ax-10}" y="{ay-15}" text-anchor="end">Thuyền a</text><text x="{bx+12}" y="{by-12}">x*</text><text x="105" y="295">Đảo D</text></svg>'
    parts.append(section('5b','Ví dụ thầy · Điểm gần nhất đến đa giác lồi','Min ½‖x−a‖² với Gx ≤ h. Dữ liệu mẫu là hình vuông [0,1]² và điểm (3,2).',cards([('Khoảng cách',q['distance']),('Hàm mục tiêu',q['objective']),('Sai số oracle',q['verification']['oracle_error'])])+svg+'<p>Bộ giải thực tế: '+esc(q['solver'])+'</p><div class="two"><div><small>Điểm gần nhất</small>'+val(q['nearest'])+'</div><div><small>Oracle hình học</small>'+val(q['oracle'])+'</div></div>'))
    checks=[v for r in e.values() for v in r.values() if isinstance(v,dict) and 'passed' in v];nav=''.join(f'<a href="#{i}">{t}</a>' for i,t in [('pilot','Pilot')]+[('ch'+str(i),'Chương '+str(i)) for i in range(1,7)]+[('5a','Vận tải'),('5b','Đa giác')]);
    css='''*{box-sizing:border-box}body{margin:0;background:#edf2f7;color:#17324c;font:16px/1.65 system-ui,Arial,sans-serif}header{background:#102e48;color:white;padding:48px max(5vw,24px)}header h1{font-size:clamp(32px,4vw,52px);margin:0}header p{color:#c5d7e8}nav{position:sticky;top:0;background:white;padding:12px 5vw;display:flex;gap:10px;flex-wrap:wrap;border-bottom:1px solid #dce5ee;z-index:2}nav a{color:#087f82;text-decoration:none;font-weight:650;padding:5px 10px}main{max-width:1160px;margin:auto;padding:24px}section{background:white;border:1px solid #dce5ee;border-radius:20px;padding:28px;margin:20px 0;scroll-margin-top:90px}h2{font-size:29px;line-height:1.2;margin:8px 0}h3{font-size:18px}.eyebrow,small{font-size:13px;font-weight:700;color:#5c738b;display:block;text-transform:uppercase;letter-spacing:.03em}.lead{color:#536c83}.two,.metrics,.equation{display:flex;gap:16px;flex-wrap:wrap;align-items:center}.two>div,.metrics>div{flex:1;min-width:180px}.metrics>div,.check{background:#f5f8fb;border:1px solid #e0e9ef;border-radius:12px;padding:16px;margin:10px 0}.metrics strong{font-size:24px;display:block}.equation{justify-content:center;padding:16px}.matrix{overflow:auto}.matrix table{border-spacing:5px}.matrix td{background:#e1f0ef;border-radius:5px;padding:8px 13px;text-align:center;font-variant-numeric:tabular-nums;font-weight:650}.data{width:100%;border-collapse:collapse}.data th,.data td{text-align:left;padding:10px;border-bottom:1px solid #e2e8ef}.data th{background:#eff4f8}.scroll{overflow:auto}.status{float:right;font-size:13px;border-radius:5px;padding:3px 9px}.ok{background:#ddf4e9;color:#11613d}.bad{background:#ffe5e5;color:#a32121}figure{margin:22px 0;border:1px solid #dce5ee;border-radius:12px;padding:15px}img{display:block;width:100%;max-width:800px;margin:auto}figcaption{color:#526b80;text-align:center}svg{width:100%;max-width:550px;display:block;margin:auto}details{margin:16px 0}summary{cursor:pointer;color:#087f82;font-weight:700}@media print{nav{display:none}body{background:white}section{break-inside:auto}figure,.check{break-inside:avoid}header{padding:20px}main{padding:0}}'''
    doc='<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ML Math · Minh chứng</title><style>'+css+'</style><header><div>UTH / MATHEMATICS FOR MACHINE LEARNING</div><h1>Minh chứng thực nghiệm</h1><p>Kết quả Python thực thi · '+esc(datetime.now().isoformat(timespec='seconds'))+' · Dữ liệu mẫu tái lập</p></header><nav>'+nav+'</nav><main>'+cards([('Chương',6),('Đối chiếu đạt trong evidence',f'{sum(c["passed"] for c in checks)}/{len(checks)}'),('Hình thực nghiệm',7)])+'<p>Đây là báo cáo ảnh chụp kết quả của lần chạy này, không phải giao diện nhập liệu. Các đối chiếu chỉ áp dụng cho ca thử được thực hiện, không xác nhận toàn bộ yêu cầu đề bài.</p>'+''.join(parts)+'</main></html>'
    path=OUT/'evidence_report.html';path.write_text(doc,encoding='utf-8');print('HTML:',path)
if __name__=='__main__':main()
