document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('dietForm');
    const statusMessage = document.getElementById('statusMessage');
    
    const modalOverlay = document.getElementById('modalOverlay');
    const closeModalButton = document.getElementById('closeModalButton');
    const resultFrame = document.getElementById('resultFrame');

    const SERVER_URL = 'http://127.0.0.1:5004/api/optimize';

    
    closeModalButton.addEventListener('click', () => {
        modalOverlay.style.display = 'none';
        resultFrame.src = "about:blank"; 
    });

    form.addEventListener('submit', async (e) => {
        e.preventDefault(); 

        statusMessage.textContent = 'Veriler sunucuya gönderiliyor ve model çalıştırılıyor...';
        statusMessage.style.backgroundColor = '#ffe0b2'; 

        const dataToSend = {
            user_id: document.getElementById('userId').value,
            cinsiyet: document.getElementById('cinsiyet').value, 
            yas: parseInt(document.getElementById('yas').value), 
            kilo: parseInt(document.getElementById('kilo').value), 
            boy: parseInt(document.getElementById('boy').value), 
            
            kisitlama_vegan: false,
            kisitlama_alerji: false,
            kisitlama_kanser: false,
            hedef_sure: 30 
        };

        try {
            const response = await fetch(SERVER_URL, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(dataToSend),
            });

            const result = await response.json();

            if (result.success) {
                statusMessage.textContent = `Başarılı! Optimizasyon Tamamlandı.`;
                statusMessage.style.backgroundColor = '#d4edda'; 
                
                displayResultsInModal(result);

            } else {
                statusMessage.textContent = `Optimizasyon Hatası: ${result.message}`;
                statusMessage.style.backgroundColor = '#f8d7da';
                modalOverlay.style.display = 'none'; 
            }

        } catch (error) {
            statusMessage.textContent = `Bağlantı Hatası: Sunucuya ulaşılamıyor. (IP adresi veya portu kontrol edin.)`;
            statusMessage.style.backgroundColor = '#f8d7da';
            console.error('Fetch error:', error);
            modalOverlay.style.display = 'none'; 
        }
    });
    
    function displayResultsInModal(resultData) {
        const diyetListesi = resultData.diyet_listesi;
        const gunlukOzet = resultData.gunluk_ozet; 
        const toplamMaliyet = resultData.toplam_maliyet;
        const resultFrame = document.getElementById('resultFrame');
        
        let takvimHTML = '<div class="calendar-grid">';
        let detayHTML = '';
        const meals = ["Sabah", "Oglen", "Aksam"];

        for (let day = 1; day <= 30; day++) {
            const dayKey = `Gun_${day}`;
            const ozet = gunlukOzet ? gunlukOzet[dayKey] : null; 
            const ozetKcalYuzde = ozet ? ozet.Kcal_Yuzde : 0;
            
            let dayStatusClass = 'status-default';
            if (ozetKcalYuzde >= 95 && ozetKcalYuzde <= 105) {
                dayStatusClass = 'status-success'; 
            } else if (ozetKcalYuzde > 105) {
                dayStatusClass = 'status-warning'; 
            } else if (ozetKcalYuzde > 0) {
                dayStatusClass = 'status-error'; 
            }
            
            takvimHTML += `<button class="day-button ${dayStatusClass}" data-day="${day}">
                                GÜN ${day}
                                <span class="kcal-info">${ozet ? ozet.Alinan_Kcal : 'N/A'} Kcal</span>
                           </button>`;
            
            const dayDiet = diyetListesi[dayKey] || {};
            
            let raporTablosu = '';
            if (ozet) {
                 raporTablosu = `
                    <div class="daily-report-summary">
                        <h3>Günlük Optimizasyon Raporu</h3>
                        <table>
                            <thead>
                                <tr>
                                    <th>Metrik</th>
                                    <th>Hedef Değer</th>
                                    <th>Alınan Değer</th>
                                    <th>Uyum Durumu</th>
                                </tr>
                            </thead>
                            <tbody>
                                ${generateReportRow('Kalori (kcal)', ozet.Hedef_Kcal, ozet.Alinan_Kcal, ozet.Kcal_Yuzde)}
                                ${generateReportRow('Protein (gr)', ozet.Hedef_Protein, ozet.Alinan_Protein, ozet.Protein_Yuzde)}
                                ${generateReportRow('Yağ (gr)', ozet.Hedef_Yag, ozet.Alinan_Yag, ozet.Yag_Yuzde)}
                                ${generateReportRow('Karbonhidrat (gr)', ozet.Hedef_Karb, ozet.Alinan_Karb, ozet.Karb_Yuzde)}
                            </tbody>
                        </table>
                        
                        ${generateProgressBar('Günlük Kalori Hedefi', ozet.Hedef_Kcal, ozet.Alinan_Kcal)}
                    </div>
                `;
            }

            let mealTabsHTML = '<div class="day-tabs">';
            let mealContentsHTML = '';
            
            meals.forEach((meal, index) => {
                const isActive = index === 0 ? 'active' : '';
                const mealDisplay = meal.replace('_', ' ');
                
                mealTabsHTML += `<button class="meal-tab-button ${isActive}" data-meal="${meal}" data-day="${day}">${mealDisplay}</button>`;

                const mealDiet = dayDiet[meal] || {};
                let tableHTML = '<table><thead><tr><th>Yiyecek</th><th>Miktar (Porsiyon/gr)</th></tr></thead><tbody>';
                let hasContent = false;
                
                for (const [item, amount] of Object.entries(mealDiet)) {
                    tableHTML += `<tr><td>${item.replace('_', ' ')}</td><td>${amount.toFixed(2)}</td></tr>`;
                    hasContent = true;
                }
                tableHTML += '</tbody></table>';

                mealContentsHTML += `<div id="day-${day}-${meal}" class="meal-content ${isActive}">
                                         ${hasContent ? tableHTML : "<p>Bu öğün için optimize edilmiş yiyecek bulunamadı.</p>"}
                                     </div>`;
            });

            mealTabsHTML += '</div>';

            detayHTML += `<div class="day-detail" id="day-detail-${day}" style="display:none;">
                            <h3>Gün ${day} Diyet Detayı</h3>
                            ${raporTablosu}
                            <hr style="margin: 15px 0;">
                            ${mealTabsHTML}
                            ${mealContentsHTML}
                          </div>`;
        }

        takvimHTML += '</div>';
        
        function generateReportRow(metric, hedef, alinan, yuzde) {
            if (!hedef) return '';
            let durumText = 'Uyumlu';
            let durumClass = 'report-success';

            if (yuzde < 95 || yuzde > 105) {
                durumText = yuzde > 105 ? 'Hedef Aşıldı' : 'Hedef Altında';
                durumClass = yuzde > 105 ? 'report-warning' : 'report-error';
            }
            
            return `<tr>
                        <td>${metric}</td>
                        <td>${hedef.toFixed(0)}</td>
                        <td>${alinan.toFixed(2)}</td>
                        <td class="${durumClass}">${durumText} (${yuzde.toFixed(1)}%)</td>
                    </tr>`;
        }
        
        function generateProgressBar(title, hedef, alinan) {
             const progress = Math.min(100, (alinan / hedef) * 100);
             let barClass = 'progress-bar-success';
             if (progress < 95) barClass = 'progress-bar-error';
             if (progress > 105) barClass = 'progress-bar-warning';
             
             return `<div class="progress-container">
                        <p>${title}: ${alinan.toFixed(0)} / ${hedef.toFixed(0)} kcal</p>
                        <div class="progress-bar-background">
                           <div class="progress-bar ${barClass}" style="width: ${progress}%" data-progress="${progress.toFixed(0)}%"></div>
                        </div>
                     </div>`;
        }

        const frameContent = `
            <!DOCTYPE html>
            <html>
            <head>
                <title>30 Günlük Diyet Planı</title>
                <style>
                    /* YENİ EKLENECEK STİLLER */
                    body { font-family: Arial, sans-serif; padding: 0 10px; color: #333; margin: 0; }
                    h2 { color: #007bff; margin-top: 5px; }
                    
                    /* Takvim Görselleştirmesi */
                    .calendar-grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 10px; margin-bottom: 20px; }
                    .day-button { padding: 10px 5px; cursor: pointer; border: 1px solid #ccc; background-color: #f9f9f9; border-radius: 4px; transition: all 0.3s ease; height: 70px; display: flex; flex-direction: column; justify-content: center; align-items: center; }
                    .day-button.active { background-color: #007bff; color: white; border: 3px solid #007bff; }
                    .kcal-info { font-size: 0.8em; margin-top: 5px; font-weight: bold; }
                    
                    /* Renk Kodlaması */
                    .status-success { background-color: #d4edda; border-color: #4CAF50 !important; }
                    .status-warning { background-color: #fff3cd; border-color: #ffc107 !important; }
                    .status-error { background-color: #f8d7da; border-color: #dc3545 !important; }
                    
                    /* Sekme ve Detay Stilleri */
                    .day-detail { margin-top: 15px; border-top: 2px solid #007bff; padding-top: 15px; }
                    .day-tabs { display: flex; }
                    .meal-tab-button { padding: 8px 12px; cursor: pointer; border: 1px solid #ccc; border-bottom: none; margin-right: 5px; background-color: #eee; font-size: 14px; transition: background-color 0.3s; }
                    .meal-tab-button.active { background-color: #007bff; color: white; }
                    .meal-content { display: none; border: 1px solid #ccc; padding: 10px; }
                    .meal-content.active { display: block; }
                    table { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 13px; }
                    th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }

                    /* Rapor Tablosu Stilleri */
                    .daily-report-summary table { margin-bottom: 15px; }
                    .report-success { color: #155724; background-color: #d4edda; font-weight: bold; }
                    .report-warning { color: #856404; background-color: #fff3cd; }
                    .report-error { color: #721c24; background-color: #f8d7da; font-weight: bold; }

                    /* İlerleme Çubuğu Animasyonu */
                    .progress-container { margin: 15px 0; }
                    .progress-bar-background { background-color: #e9ecef; border-radius: 5px; height: 25px; overflow: hidden; }
                    .progress-bar { height: 100%; transition: width 1s ease-out; /* Animasyon! */ }
                    .progress-bar-success { background-color: #28a745; }
                    .progress-bar-warning { background-color: #ffc107; }
                    .progress-bar-error { background-color: #dc3545; }
                </style>
            </head>
            <body>
                <h2>30 Günlük Optimal Diyet Planı</h2>
                <p>Toplam Plan Maliyeti: ${toplamMaliyet ? toplamMaliyet.toFixed(2) : 'N/A'} TL</p>
                
                ${takvimHTML}
                <div id="detailView">${detayHTML}</div>

                <script>
                    // Frame İçi JavaScript: Takvim ve Sekme Mantığı
                    function initializeCalendarLogic() {
                        // Gün Seçimi Mantığı
                        document.querySelectorAll('.day-button').forEach(button => {
                            button.addEventListener('click', () => {
                                const day = button.getAttribute('data-day');
                                
                                document.querySelectorAll('.day-button').forEach(btn => btn.classList.remove('active'));
                                button.classList.add('active');

                                document.querySelectorAll('.day-detail').forEach(detail => detail.style.display = 'none');
                                const activeDetail = document.getElementById('day-detail-' + day);
                                activeDetail.style.display = 'block';

                                // İlk öğün sekmesini (Sabah) otomatik seç
                                const firstMealTab = activeDetail.querySelector('.meal-tab-button');
                                if(firstMealTab) firstMealTab.click();
                            });
                        });

                        // Öğün Sekmesi Geçiş Mantığı
                        document.querySelectorAll('.meal-tab-button').forEach(button => {
                            button.addEventListener('click', () => {
                                const day = button.getAttribute('data-day');
                                const meal = button.getAttribute('data-meal');
                                const parentDetail = document.getElementById('day-detail-' + day);

                                parentDetail.querySelectorAll('.meal-tab-button').forEach(btn => btn.classList.remove('active'));
                                button.classList.add('active');

                                parentDetail.querySelectorAll('.meal-content').forEach(content => content.classList.remove('active'));
                                document.getElementById(\`day-\${day}-\${meal}\`).classList.add('active');
                            });
                        });
                        
                        // İlerleme çubuğu animasyonunu başlat
                        document.querySelectorAll('.progress-bar').forEach(bar => {
                            bar.style.width = bar.getAttribute('data-progress');
                        });
                        
                        // Sayfa yüklendiğinde ilk günü otomatik seç
                        const firstDayButton = document.querySelector('.day-button[data-day="1"]');
                        if (firstDayButton) firstDayButton.click();
                    }
                    
                    // HTML yüklendikten sonra mantığı başlat
                    window.onload = initializeCalendarLogic;
                </script>
            </body>
            </html>
        `;

        const frameDoc = resultFrame.contentWindow.document;
        frameDoc.open();
        frameDoc.write(frameContent);
        frameDoc.close();
        modalOverlay.style.display = 'block';
    }
});