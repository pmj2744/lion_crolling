import pandas as pd

print("최종 HTML 변환을 시작합니다...")

try:
    df = pd.read_csv("quotes_data.csv")
    
    html_styles_and_scripts = """
    <style>
        body {
            font-family: 'Malgun Gothic', sans-serif;
            background-color: #fcfbfa;
            color: #2c3e50;
            margin: 40px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        
        .header-container {
            display: flex;
            align-items: center;
            justify-content: space-between;
            width: 90%;
            max-width: 1200px;
            border-bottom: 1px solid #e2e8f0;
            padding-bottom: 20px;
            margin-bottom: 30px;
        }
        
        h1 {
            color: #2d5a27;
            margin: 0;
            font-size: 1.8rem;
            font-weight: 700;
        }
        
        .controls {
            display: flex;
            align-items: center;
            gap: 20px;
        }
        
        .random-btn {
            background-color: #f1f6f0;
            border: 1px solid #a3b899;
            color: #2d5a27;
            font-size: 0.85rem;
            font-weight: bold;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
            padding: 6px 14px;
            border-radius: 6px;
            transition: all 0.2s ease;
        }
        .random-btn:hover {
            background-color: #4a7c59;
            color: white;
            border-color: #4a7c59;
        }
        
        .switch-control {
            display: flex;
            align-items: center;
        }
        
        .switch {
            position: relative;
            display: inline-block;
            width: 42px;
            height: 22px;
        }
        
        .switch input { opacity: 0; width: 0; height: 0; }
        
        .slider {
            position: absolute; cursor: pointer;
            top: 0; left: 0; right: 0; bottom: 0;
            background-color: #e2e8f0; transition: .3s; border-radius: 34px;
        }
        
        .slider:before {
            position: absolute; content: "";
            height: 16px; width: 16px; left: 3px; bottom: 3px;
            background-color: white; transition: .3s; border-radius: 50%;
        }
        
        input:checked + .slider { background-color: #4a7c59; }
        input:checked + .slider:before { transform: translateX(20px); }

        table {
            border-collapse: collapse; width: 90%; max-width: 1200px;
            background-color: #ffffff; box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
            border-radius: 12px; overflow: hidden; margin-bottom: 50px;
        }
        
        th { background-color: #4a7c59; color: #ffffff; font-size: 1rem; padding: 18px 20px; }
        td { padding: 20px; border-bottom: 1px solid #f1f5f9; font-size: 0.95rem; line-height: 1.6; }
        
        td:nth-child(1) { 
            text-align: left; 
            font-family: 'Georgia', serif; font-size: 1.1rem; font-style: italic; 
            color: #1e293b; width: 45%; background-color: #fcfdfc;
        }
        td:nth-child(2) { text-align: center; font-weight: bold; color: #334155; } 
        td:nth-child(3), td:nth-child(4) { text-align: center; color: #64748b; font-size: 0.85rem; }    
        
        tr:not(:first-child):hover { background-color: #f8fafc; transition: 0.2s; cursor: pointer; }
        tr:hover td:nth-child(1) { background-color: #f8fafc; }

        /* 한글 번역 텍스트 스타일 수정 (말머리가 빠져서 색감과 가독성을 높임) */
        .ko-text {
            display: none; 
            color: #5c6f59; /* 조금 더 부드러운 올리브 그레이 색상 */
            font-family: 'Malgun Gothic', sans-serif;
            font-style: normal !important; 
            font-size: 0.88rem; 
            margin-top: 10px;
            border-top: 1px dashed #e2e8f0; 
            padding-top: 8px;
            font-weight: 500;
        }

        .toast {
            position: fixed; bottom: -60px; left: 50%; transform: translateX(-50%);
            background-color: #334155; color: #fff; padding: 10px 25px;
            border-radius: 8px; font-size: 0.9rem; transition: 0.4s; z-index: 1000;
        }
        .toast.show { bottom: 30px; }

        .modal-overlay {
            position: fixed; top: 0; left: 0; width: 100%; height: 100%;
            background: rgba(0,0,0,0.3); display: none; justify-content: center; align-items: center; z-index: 2000;
        }
        .modal-content {
            background: white; padding: 40px; border-radius: 12px; max-width: 500px; width: 90%;
            text-align: center; box-shadow: 0 20px 25px -5px rgba(0,0,0,0.1);
        }
        .modal-quote { font-family: 'Georgia', serif; font-size: 1.3rem; font-style: italic; color: #1e293b; margin-bottom: 15px; }
        .modal-author { font-weight: bold; color: #64748b; margin-bottom: 25px; }
        .close-modal-btn { background: #f1f5f9; color: #475569; border: none; padding: 8px 20px; border-radius: 6px; cursor: pointer; }
    </style>

    <script>
        // 스위치 온오프 제어
        function toggleTranslation(checkbox) {
            var koTexts = document.querySelectorAll('.ko-text');
            if (checkbox.checked) {
                koTexts.forEach(function(el) { el.style.display = 'block'; });
            } else {
                koTexts.forEach(function(el) { el.style.display = 'none'; });
            }
        }

        // 클릭 시 복사 기능
        function copyQuote(element) {
            var text = element.innerText.split('\\n')[0]; // 줄바꿈 뒤의 한글은 제외하고 복사되도록 정교화
            navigator.clipboard.writeText(text).then(function() {
                var toast = document.getElementById('toast');
                toast.classList.add('show');
                setTimeout(function() { toast.classList.remove('show'); }, 2000);
            });
        }

        // 랜덤 추천 팝업 기능
        function showRandomQuote() {
            var rows = document.querySelectorAll('tbody tr');
            var randomIndex = Math.floor(Math.random() * rows.length);
            var selectedRow = rows[randomIndex];
            var quote = selectedRow.cells[0].innerText.split('\\n')[0];
            var author = selectedRow.cells[1].innerText;
            document.getElementById('modalQuote').innerText = quote;
            document.getElementById('modalAuthor').innerText = "- " + author;
            document.getElementById('modalOverlay').style.display = 'flex';
        }

        function closeModal() {
            document.getElementById('modalOverlay').style.display = 'none';
        }
    </script>
    """
    
    html_header = """
    <div class="header-container">
        <h1>Quotes Collection (Truth)</h1>
        <div class="controls">
            <button class="random-btn" onclick="showRandomQuote()">🎲 랜덤 추천</button>
            <div class="switch-control">
                <label class="switch">
                    <input type="checkbox" onchange="toggleTranslation(this)">
                    <span class="slider"></span>
                </label>
            </div>
        </div>
    </div>
    """
    
    ko_translations = [
        "내가 나 자신에게 말하는 이유는 내가 수용할 수 있는 답을 주는 유일한 사람이 나이기 때문이다.",
        "진실이 신발을 신는 동안 거짓은 세상의 반을 한 바퀴 돌 수 있다.",
        "진실은 덤블도어가 한숨을 쉬며 말했다. 그것은 아름답고도 끔찍한 것이며, 따라서 매우 조심스럽게 다루어야 한다.",
        "가치가 없는 사람들에게는 절대 진실을 말하지 말아라."
    ]
    
    html_table = "<table><thead><tr>"
    for col in df.columns:
        html_table += f"<th>{col}</th>"
    html_table += "</tr></thead><tbody>"
    
    for idx, row in df.iterrows():
        html_table += f"<tr onclick='copyQuote(this)' title='클릭 시 복사'>"
        quote_content = row.iloc[0]
        ko_content = ko_translations[idx] if idx < len(ko_translations) else "진실에 관한 깊은 명언입니다."
        
        # [수정] '번역:' 말머리를 삭제하고 한글 명언만 렌더링되도록 수정
        html_table += f"<td>{quote_content}<div class='ko-text'>{ko_content}</div></td>"
        
        for cell in row.iloc[1:]:
            html_table += f"<td>{cell}</td>"
        html_table += "</tr>"
    html_table += "</tbody></table>"
    
    html_popups = """
    <div id="toast" class="toast">복사되었습니다!</div>
    <div id="modalOverlay" class="modal-overlay" onclick="closeModal()">
        <div class="modal-content" onclick="event.stopPropagation()">
            <div id="modalQuote" class="modal-quote"></div>
            <div id="modalAuthor" class="modal-author"></div>
            <button class="close-modal-btn" onclick="closeModal()">닫기</button>
        </div>
    </div>
    """
    
    final_html = html_styles_and_scripts + html_header + html_table + html_popups
    
    with open("result.html", "w", encoding="utf-8") as f:
        f.write(final_html)
        
    print("말머리가 깔끔하게 정리된 최종 'result.html' 파일 생성이 완료되었습니다.")

except FileNotFoundError:
    print("CSV 파일을 찾을 수 없습니다.")