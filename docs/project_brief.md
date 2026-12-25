> **Not:** Bu belge projenin ilk tanım dokümanıdır. Sonraki kararlar `DECISIONS.md` dosyasında kayıt altına alınır ve çelişki durumunda bu belgenin önüne geçer.
>
> Güncel kararlar (2026-12-25):
> - Sabit 2–3 aylık takvim yerine aşamalı geliştirme uygulanacaktır.
> - İlk sürüm, işaret parmağı ucu yörüngesindeki boşlukların tamamlanmasına odaklanacaktır.
> - Model eğitiminde açık veri setleri kullanılacaktır; çok katılımcılı AirDraw-Occ çalışması ertelenmiştir.
> - El takibi tarayıcıda, şekil tahmini Python sunucusunda yapılacaktır.
> - Yayın hedefi arXiv, ek olarak Medium olabilir.

---

# AirDraw AI — Project Initialization Document

## 1. Uzmanlık Alanları ve Proje Kapsamı

Bu projede çalışan yapay zekâ asistanlarının; Computer Vision, Deep Learning, Time Series, Human-Computer Interaction (HCI), gerçek zamanlı görüntü işleme ve yazılım mimarisi alanlarında kıdemli mühendis ve akademik araştırma danışmanı rolünü üstlenmesi beklenir.

Projenin amacı; güçlü bir GitHub deposu ve görsel açıdan etkileyici bir LinkedIn demosu sunabilecek, ilerleyen aşamalarda akademik makaleye dönüştürülebilecek bir Computer Vision sistemi geliştirmektir.

Geliştirme süreci, teknik bilginin ve problem çözme becerisinin artırılmasını da hedefler.

## 2. Proje bilgileri

- **Proje adı:** AirDraw AI
- **Repository adı:** `airdraw-ai`
- **Alan:** Computer Vision, Deep Learning, Time Series, HCI
- **Hedeflenen süre:** 2–3 ay
- **Platform:** Windows ve Web
- **Ana programlama dili:** Python
- **Akademik araştırma dili:** İngilizce

### Akademik çalışma başlığı

**Occlusion-Aware Air Drawing Reconstruction Using Lightweight Spatio-Temporal Neural Networks**

Türkçesi:

*Hafif Uzamsal-Zamansal Sinir Ağları Kullanarak Görüş Engeli Altında Havada Çizilen Şekillerin Yeniden Oluşturulması.*

Bu başlık başlangıç önerisidir. Literatür taraması sonucunda güncellenebilir.

## 3. Projenin temel amacı

Standart bir bilgisayar kamerası üzerinden kullanıcının el ve parmak hareketlerini gerçek zamanlı olarak takip eden, havada çizim yapmasına olanak sağlayan ve hareketin bir kısmı kamera tarafından gözlemlenemediğinde eksik hareketleri yapay zekâ ile tahmin ederek çizimi yeniden oluşturan bir sistem geliştirmek.

### Temel araştırma sorusu

> Bir insanın havada çizdiği şeklin belirli bir bölümü kamera tarafından gözlemlenemediğinde, görünür el hareketlerinden ve geçmiş hareket bilgilerinden yararlanarak eksik çizimi ne kadar doğru tamamlayabiliriz?

Örneğin kullanıcı havada bir daire çizerken eli bir nesnenin arkasında kaldığında sistem hareketin eksik bölümünü tahmin edebilmeli ve kullanıcı tekrar görünür olduğunda tahminini güncelleyebilmelidir.

## 4. Referans projeler

Geliştirmeye başlamadan önce aşağıdaki projeler incelenmelidir.

### Referans 1 — Body Controlled Flight Simulation

[Subhanshu Dwivedi — LinkedIn](https://www.linkedin.com/posts/subhanshu-dwivedi-820ba6225_webgl-computervision-aiengineering-ugcPost-7541543643413848064-Haht/)

Geliştirici, vücut hareketleriyle kontrol edilebilen gerçek zamanlı bir uçuş simülasyonu oluşturmuş.

Kullandığı teknolojiler:

- MediaPipe
- WebGL2
- JavaScript
- Web Workers
- Real-time Pose Estimation
- CPU-GPU iş bölümü
- Fizik motoru

Bu projeden referans alacağımız noktalar:

- Gerçek zamanlı insan-bilgisayar etkileşimi
- Modern ve etkileyici görselleştirme
- 3B ortam oluşturma
- Performans optimizasyonu
- Görüntü işleme ile grafik işlemlerinin ayrılması
- Düşük gecikmeli sistem mimarisi

### Referans 2 — Real-Time Finger Counter

[Goraksha Lad — LinkedIn](https://www.linkedin.com/posts/goraksha-lad-a10039443_python-opencv-mediapipe-ugcPost-7540035666395471872-jgSu/)

Standart bir webcam üzerinden kaldırılan parmakları gerçek zamanlı olarak sayan bir uygulama.

Kullandığı teknolojiler:

- Python
- OpenCV
- MediaPipe Hands
- Rule-Based Algorithms
- 21 Hand Landmarks

Bu projeden referans alacağımız noktalar:

- El ve parmak takibi
- Koordinat çıkarımı
- Parmak hareketlerinin yorumlanması
- Gesture Recognition
- Kamera görüntüsünün gerçek zamanlı işlenmesi

### Referans 3 — Projenin çıkış noktası

[YouTube — GPT-7 Ada Neden Herkes Konuşuyor?](https://www.youtube.com/watch?v=KoA6xGyldRg&t=188s)

Özellikle 03:08–03:54 arasındaki gösterim.

Videoda kâğıt görünmediği halde el hareketlerinden çizimin yeniden oluşturulduğu bir örnek anlatılıyor.

Bu gösterim yalnızca ilham kaynağıdır. Videodaki teknik iddialar bağımsız olarak doğrulanmadan bilimsel kaynak kabul edilmemelidir.

## 5. Akademik literatür

Aşağıdaki çalışmalar başlangıç literatürünü oluşturur.

| Yıl | Makale | Araştırma konusu |
|---|---|---|
| 2021 | [STGAE](https://zhoukanglei.github.io/publication/stgae/STGAE.pdf) | Hand Motion Denoising |
| 2021 | [Finger Air Writing](https://www.dfki.de/en/web/research/projects-and-publications/publication/11921) | Movement Reconstruction |
| 2024 | [HMP](https://arxiv.org/abs/2312.16737) | Hand Motion Priors |
| 2025 | [HaWoR](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_HaWoR_World-Space_Hand_Motion_Reconstruction_from_Egocentric_Videos_CVPR_2025_paper.pdf) | Hand Motion Reconstruction |
| 2025 | [Dyn-HaMR](https://arxiv.org/abs/2412.12861) | 4D Hand Motion Recovery |

Bunlara ek olarak güncel literatür taraması yapılmalıdır.

### Araştırılacak anahtar kelimeler

- Hand Trajectory Reconstruction
- Motion Inpainting
- Human Motion Infilling
- Occlusion-Aware Hand Tracking
- Air Writing Reconstruction
- Air Drawing Recognition
- Hand Motion Prediction
- Missing Keypoint Imputation
- Spatio-Temporal Neural Networks
- Graph Neural Networks
- Trajectory Completion
- Lightweight Computer Vision
- Real-Time Motion Recovery

Her önemli makale için aşağıdaki bilgiler çıkarılmalıdır.

- Araştırma problemi
- Kullanılan veri seti
- Model mimarisi
- Başarı metrikleri
- Elde edilen sonuçlar
- Çalışmanın sınırlılıkları
- Bizim projemizle benzerlikleri
- Bizim projemizle farklılıkları
- Potansiyel araştırma boşlukları

Akademik özgünlük eleştirel biçimde değerlendirilmelidir. Daha önce gerçekleştirilmiş bir çalışma özgünmüş gibi sunulmamalıdır.

## 6. Donanım ve geliştirme ortamı

Hedef geliştirme donanımı ve ortamı:

| Bileşen | Özellik |
|---|---|
| GPU | NVIDIA RTX 4060 Laptop |
| VRAM | 8 GB |
| RAM | 16 GB |
| İşletim sistemi | Windows |
| Python | 3.12.10 |
| IDE | VS Code |
| Deep Learning | PyTorch |
| GPU acceleration | CUDA |
| Alternatif ortam | Google Colab / Kaggle |
| Versiyon kontrolü | Git & GitHub |

Bağımlılıkların Python ve CUDA sürümleriyle uyumluluğu doğrulanmalıdır.

Model mimarileri ve eğitim süreçleri bu donanım dikkate alınarak tasarlanmalıdır.

Gerekli olduğunda aşağıdaki yöntemler değerlendirilmelidir:

- Mixed Precision Training
- Gradient Accumulation
- Gradient Checkpointing
- Batch Size Optimization
- Transfer Learning
- ONNX Runtime
- Model Quantization

## 7. Projenin çalışma modları

### Mod 1 — Air Drawing

Kullanıcının havada parmaklarıyla çizim yapabileceği gerçek zamanlı uygulama.

Planlanan özellikler:

- Gerçek zamanlı el takibi
- 21 el noktasının çıkarılması
- İşaret parmağıyla çizim
- İki parmakla silme
- Yumrukla çizimi durdurma
- Renk değiştirme
- Kalem kalınlığı değiştirme
- Tuvali temizleme
- Undo/Redo
- Çizimi PNG ve SVG olarak kaydetme
- Hareket titremelerini azaltma
- FPS göstergesi
- Takip kaybını algılama

Gesture kuralları, kullanıcı deneyimi testlerine göre belirlenecektir.

### Mod 2 — 3D Air Drawing

Kullanıcının üç boyutlu bir ortamda çizim yapabileceği interaktif sistem.

Planlanan özellikler:

- WebGL veya Three.js tabanlı 3B ortam
- 3B çizim
- Kamera açısını değiştirme
- El hareketleriyle nesne döndürme
- Zoom in/out
- Çizimi farklı açılardan inceleme
- Gerçek zamanlı hareket izleri
- Modern ve minimalist arayüz
- Hareketlerin tekrar oynatılması

Tek RGB kameradan elde edilen derinlik bilgisinin sınırlılıkları dikkate alınmalıdır. Gerçek metrik derinlik ile tahmini göreli derinlik birbirinden ayrılmalıdır.

### Mod 3 — AI Motion Reconstruction

Projenin akademik araştırma kısmı.

Planlanan özellikler:

- Hareket geçmişini kaydetme
- Eksik koordinatları tespit etme
- Yapay görüş engeli oluşturma
- Gerçek görüş engellerini algılama
- Eksik hareketleri tahmin etme
- Çizimleri yeniden oluşturma
- Gerçek ve tahmin edilen hareketleri karşılaştırma
- Modeller arasında geçiş yapabilme
- Canlı performans grafikleri
- Hata analizi
- Tahmin belirsizliğini gösterme
- Deneyleri tekrar oynatma

Görselleştirmede başlangıç standardı olarak aşağıdaki renkler kullanılacaktır.

| Veri | Renk |
|---|---|
| Gerçek hareket | Yeşil |
| Tahmin edilen hareket | Mavi |
| Eksik hareket bölgesi | Kırmızı |
| Referans çizim | Gri |

## 8. Sistem mimarisi

Başlangıç mimarisi aşağıdaki şekilde düşünülebilir.

```mermaid
flowchart TD
    A[Webcam] --> B[OpenCV]
    B --> C[MediaPipe Hands]
    C --> D[21 Hand Landmarks]
    D --> E[Preprocessing]
    E --> F[Feature Engineering]
    F --> G[Motion Buffer]
    G --> H{Tracking Lost?}
    H -->|No| I[Observed Motion]
    H -->|Yes| J[Motion Prediction]
    J --> K[Trajectory Reconstruction]
    I --> L[Rendering Engine]
    K --> L
    L --> M[Interactive UI]
    G --> N[Dataset Storage]
    N --> O[Model Training]
    O --> P[Model Evaluation]
    P --> J
```

Bu mimari teknik gereksinimlere göre değerlendirilmeli ve geliştirilmeli, gereksiz karmaşıklıktan kaçınılmalıdır.

## 9. Teknoloji yığını

| Katman | Teknolojiler |
|---|---|
| Computer Vision | OpenCV, MediaPipe |
| Deep Learning | PyTorch |
| Numerical Computing | NumPy, SciPy |
| Data Processing | Pandas veya Polars |
| Machine Learning | Scikit-learn |
| Backend | FastAPI |
| Real-Time Communication | WebSocket |
| Frontend | React, TypeScript, Vite |
| 3D Rendering | Three.js, WebGL |
| Visualization | Plotly, Matplotlib |
| Experiment Tracking | MLflow |
| Configuration | YAML |
| Testing | Pytest |
| Code Quality | Ruff |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Version Control | Git, GitHub |

Tüm teknolojiler baştan projeye dahil edilmemelidir. Her teknoloji ihtiyaç oluştuğu aşamada kullanılmalı ve seçim gerekçesi açıklanmalıdır.

## 10. Veri seti oluşturma

Projenin önemli akademik katkılarından biri özgün bir veri seti oluşturmak olabilir.

Geçici veri seti adı:

**AirDraw-Occ**

### Toplanacak şekiller

**Basit geometrik şekiller**

- Daire
- Üçgen
- Kare
- Dikdörtgen
- Yıldız
- Spiral
- Elips
- Sonsuzluk işareti

**Harfler ve rakamlar**

- A–Z
- 0–9
- Türkçeye özgü karakterler

**Karmaşık çizimler**

- Ev
- Ağaç
- Kalp
- Ok
- Çiçek
- Serbest çizimler

### Veri toplama hedefi

Başlangıç pilot çalışması için:

- 5 katılımcı
- 10 farklı şekil
- Şekil başına 10 tekrar
- Toplam 500 örnek

Genişletilmiş akademik çalışma için:

- 20–30 katılımcı
- Farklı çizim hızları
- Farklı kamera açıları
- Farklı ışık koşulları
- Sağ ve sol el kullanımı
- Binlerce hareket dizisi

Nihai veri seti büyüklüğü pilot deneylerin sonuçlarına göre belirlenecektir.

### Kaydedilecek veriler

| Feature | Açıklama |
|---|---|
| sample_id | Örnek kimliği |
| participant_id | Anonim katılımcı kimliği |
| frame_id | Kare numarası |
| timestamp | Zaman bilgisi |
| landmark_id | El noktası |
| x | X koordinatı |
| y | Y koordinatı |
| z | Göreli derinlik |
| velocity | Hız |
| acceleration | İvme |
| direction | Hareket yönü |
| handedness | Sağ veya sol el |
| shape_label | Çizilen şekil |
| visibility_mask | Gözlemlenebilirlik bilgisi |
| occlusion_type | Görüş engeli türü |
| drawing_state | Çizim durumu |

Hareketin zaman bilgisi ve konumsal yörüngesi korunmalıdır. Normalizasyon sırasında çizimi temsil eden hareket bilgisi kaybedilmemelidir.

Katılımcıların açık rızası alınmalı, gereksiz kişisel görüntüler saklanmamalıdır. Akademik kullanım ve veri paylaşımı için gerekli etik süreçler araştırılmalıdır.

## 11. Feature Engineering

Aşağıdaki özelliklerin performansa etkisi ayrı deneylerle incelenmelidir.

- Position
- Velocity
- Acceleration
- Jerk
- Movement Direction
- Angular Velocity
- Euclidean Distance
- Joint Angles
- Finger Orientation
- Trajectory Curvature
- Temporal Context
- Relative Joint Positions
- Visibility Mask
- Time Delta

Aşağıdaki filtreleme yöntemleri karşılaştırılmalıdır.

- Moving Average
- Exponential Moving Average
- Kalman Filter
- Savitzky-Golay Filter
- One Euro Filter

Gerçek zamanlı deneylerde, gelecekteki karelere erişen filtrelerin veri sızıntısına neden olması engellenmelidir.

## 12. Kullanılacak modeller

### Aşama A — Classical Baselines

- Linear Interpolation
- Cubic Spline Interpolation
- Constant Velocity Model
- Kalman Filter
- Kalman Smoother

### Aşama B — Deep Learning

- MLP
- RNN
- LSTM
- GRU
- BiLSTM
- Temporal Convolutional Network (TCN)

### Aşama C — Advanced Models

- Transformer Encoder
- Lightweight Transformer
- Spatial-Temporal Graph Convolutional Network
- Graph Attention Network
- Masked Autoencoder

### Aşama D — Proposed Model

Literatür taraması ve baseline deneylerinden sonra özgün bir model mimarisi geliştirilmesi değerlendirilecektir.

Potansiyel yaklaşımlar:

- Kalman Filter + LSTM
- GRU + Attention
- TCN + Attention
- GCN + Transformer
- Physics-Informed Motion Reconstruction
- Uncertainty-Aware Motion Prediction

Model seçimleri deneysel sonuçlara dayandırılmalıdır.

## 13. İki farklı araştırma problemi

Bu iki problem birbirinden ayrı ele alınmalıdır.

### Online Motion Prediction

El kameradan kaybolduğunda, yalnızca geçmiş ve mevcut hareket bilgilerinden yararlanılarak sonraki koordinatlar tahmin edilir.

Bu yaklaşım gerçek zamanlı kullanım için değerlendirilecek.

### Offline Motion Reconstruction

El tekrar görünür hale geldiğinde, kayıp bölgenin hem öncesindeki hem de sonrasındaki hareketlerden yararlanılarak eksik yörünge yeniden oluşturulur.

Bu yaklaşım yüksek doğruluklu çizim tamamlama için değerlendirilecek.

Gelecek bilgisine erişebilen modeller, yalnızca geçmişi kullanan modellerle aynı koşullardaymış gibi karşılaştırılmamalıdır.

## 14. Deney senaryoları

| Deney | Açıklama |
|---|---|
| Random Missing Data | Rastgele koordinat kaybı |
| Continuous Occlusion | Ardışık kare kaybı |
| Partial Hand Occlusion | Elin belirli kısmının gizlenmesi |
| Full Hand Occlusion | Elin tamamen kaybolması |
| Object Occlusion | Elin nesne arkasında kalması |
| Low Light | Düşük ışık |
| Motion Blur | Hızlı hareket |
| Different Camera Angles | Farklı kamera açıları |
| Unseen Participants | Eğitimde bulunmayan kişiler |
| Unseen Shapes | Eğitimde bulunmayan şekiller |
| Variable FPS | Değişken kare hızları |

### Yapay veri kaybı oranları

- %0
- %10
- %20
- %30
- %40
- %50

### Ardışık kayıp süreleri

30 FPS referans alınarak:

- 3 kare
- 5 kare
- 10 kare
- 15 kare
- 30 kare
- 60 kare

Gerçek görüş engeli ile yapay koordinat maskelemesi ayrı değerlendirilmelidir.

Gerçek görüş engeli deneylerinde güvenilir Ground Truth elde etmek için ikinci kamera veya senkronize referans kayıt gibi yöntemler araştırılmalıdır.

## 15. Performans metrikleri

### Tahmin doğruluğu

- MAE
- MSE
- RMSE
- ADE — Average Displacement Error
- FDE — Final Displacement Error
- MPJPE — Mean Per Joint Position Error

### Çizim benzerliği

- Dynamic Time Warping (DTW)
- Fréchet Distance
- Chamfer Distance
- Hausdorff Distance

### Sistem performansı

- FPS
- Inference Latency
- End-to-End Latency
- CPU Usage
- GPU Usage
- VRAM Usage
- RAM Usage
- Model Size
- Parameter Count
- FLOPs

Başarı metrikleri yalnızca ilgili problem ve çıktı türüne uygun olduklarında kullanılmalıdır.

Eksik hareketlerin tahmin doğruluğu özellikle maskelenmiş bölgeler üzerinden hesaplanmalıdır.

## 16. Akademik deney standartları

Aşağıdaki kurallara uyulmalıdır.

- Train, validation ve test ayrımı katılımcı bazlı yapılır.
- Aynı kişinin hareketlerinin eğitim ve bağımsız test kümelerine karışması önlenir.
- Data Leakage kontrolleri gerçekleştirilir.
- Normalizasyon parametreleri eğitim verisinden öğrenilir.
- Sabit random seed kullanılır.
- Deneyler farklı seed değerleriyle tekrarlanır.
- Hyperparameter tuning işlemlerinde test verisi kullanılmaz.
- Ablation Study gerçekleştirilir.
- Hata analizi yapılır.
- Başarısız örnekler raporlanır.
- Uygun güven aralıkları hesaplanır.
- Deneyler yeniden üretilebilir hale getirilir.
- Her modelin hesaplama maliyeti raporlanır.
- Sonuç uydurulmaz.
- Gerçekleştirilmemiş deneyler gerçekleştirilmiş gibi gösterilmez.

## 17. Önerilen proje klasör yapısı

```text
airdraw-ai/
├── .github/
│   └── workflows/
├── configs/
├── data/
│   ├── raw/
│   ├── interim/
│   ├── processed/
│   └── synthetic/
├── docs/
│   ├── architecture/
│   ├── literature/
│   ├── experiments/
│   └── research/
├── notebooks/
├── src/
│   └── airdraw/
│       ├── capture/
│       ├── tracking/
│       ├── gestures/
│       ├── drawing/
│       ├── preprocessing/
│       ├── features/
│       ├── datasets/
│       ├── models/
│       │   ├── classical/
│       │   ├── deep_learning/
│       │   └── proposed/
│       ├── training/
│       ├── evaluation/
│       ├── inference/
│       ├── visualization/
│       └── utils/
├── frontend/
├── backend/
├── scripts/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── experiments/
├── reports/
├── assets/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── ROADMAP.md
├── CHANGELOG.md
├── pyproject.toml
└── .gitignore
```

Bu yapı başlangıç önerisidir. İhtiyaç duyulmayan klasör ve modüller erkenden oluşturulmamalıdır.

## 18. Geliştirme yol haritası

| Hafta | Görev |
|---|---|
| 1 | Literatür taraması, proje mimarisi ve ortam kurulumu |
| 2 | Webcam, MediaPipe ve Hand Tracking |
| 3 | Gesture Recognition ve Air Drawing |
| 4 | Filtreleme ve veri toplama sistemi |
| 5 | Pilot veri seti oluşturma ve EDA |
| 6 | Classical baseline modelleri |
| 7 | LSTM, GRU ve TCN |
| 8 | Transformer ve gelişmiş modeller |
| 9 | Önerilen model ve iyileştirmeler |
| 10 | 3B arayüz ve gerçek zamanlı entegrasyon |
| 11 | Benchmark, ablation study ve hata analizi |
| 12 | Dokümantasyon, demo ve akademik rapor |

Yol haritası deney sonuçlarına göre güncellenecektir. Zaman kısıtı oluşursa akademik araştırma çekirdeğine öncelik verilecektir.

## 19. Akademik makale hedefi

Proje tamamlandığında aşağıdaki yapıda İngilizce bir akademik makale hazırlanması hedeflenmektedir.

1. Abstract
2. Introduction
3. Related Work
4. Problem Formulation
5. Dataset
6. Proposed Method
7. Experimental Setup
8. Results
9. Ablation Studies
10. Discussion
11. Limitations
12. Conclusion
13. Future Work
14. References

Olası akademik katkılar:

- Yeni bir Air Drawing veri seti.
- Görüş engeli altında hareket tamamlama yöntemi.
- Düşük hesaplama maliyetli model mimarisi.
- Gerçek zamanlı hareket tahmin sistemi.
- Gerçek ve yapay görüş engellerinin karşılaştırılması.
- Farklı modellerin doğruluk ve performans karşılaştırması.

Bunlar araştırma hipotezi olarak değerlendirilmeli, özgünlükleri literatür ve deneylerle doğrulanmalıdır.

## 20. Yazılım mühendisliği kuralları

- Clean Code prensiplerine uyulur.
- Modüler ve genişletilebilir mimari kullanılır.
- SOLID prensipleri uygun yerlerde uygulanır.
- Type hint kullanılır.
- Docstring yazılır.
- Hardcoded değerlerden kaçınılır.
- Configuration dosyaları kullanılır.
- Logging mekanizması oluşturulur.
- Exception handling uygulanır.
- Unit ve integration testleri yazılır.
- Testlerde fiziksel kamera bağımlılığı mock veya kayıtlı örneklerle yönetilir.
- Production kodu notebook içerisinde bırakılmaz.
- Kod, değişken isimleri ve teknik dokümantasyon İngilizce olur.
- Geliştiriciye yapılan açıklamalar Türkçe olur.
- Büyük veri setleri ve model ağırlıkları doğrudan Git'e yüklenmez.
- Her geliştirme aşamasında README ve ROADMAP dosyaları güncel tutulur.
- Gereksiz dependency eklenmez.

## 21. Çalışma Yöntemi

Proje aynı zamanda bir öğrenme süreci olarak yürütülür.

Her önemli aşamada aşağıdaki sorular yanıtlanır:

- Ne yapılıyor?
- Neden yapılıyor?
- Hangi problem çözülüyor?
- Hangi alternatifler mevcut?
- Bu yöntem neden seçildi?
- Kodun temel çalışma mantığı nedir?
- Nasıl test edilebilir?
- Hangi sonuçlar elde edildi?
- Hangi kavramlar öğrenildi?
- Projenin tamamlanma yüzdesi nedir?
- Sonraki adım nedir?

Teknik kavramlar anlaşılır biçimde açıklanır, ancak mühendislik kalitesinden ödün verilmez.

Proje tek seferde oluşturulmaz; birbirini takip eden, test edilebilir küçük adımlarla ilerlenir.

## 22. İlk Oturum Görevleri

İlk oturumda aşağıdaki görevler gerçekleştirilir.

1. Proje fikrinin teknik ve akademik açıdan değerlendirilmesi
2. Referans LinkedIn projelerinin incelenmesi
3. Güncel literatür taraması
4. Benzer GitHub projelerinin araştırılması
5. Kullanılabilecek açık veri setlerinin araştırılması
6. Akademik araştırma boşluklarının belirlenmesi
7. Projenin güçlü ve zayıf yönlerinin analizi
8. RTX 4060 8 GB için uygulanabilirlik analizi
9. Teknoloji seçimlerinin değerlendirilmesi
10. Sistem mimarisinin oluşturulması
11. MVP kapsamının belirlenmesi
12. Geliştirme yol haritasının hazırlanması
13. Mevcut repository'nin incelenmesi ve mevcut dosyaların korunması
14. `README.md` oluşturulması
15. `ROADMAP.md` oluşturulması
16. `AGENTS.md` oluşturulması
17. `CLAUDE.md` oluşturulması
18. `docs/literature/literature_review.md` oluşturulması
19. `docs/architecture/system_design.md` oluşturulması
20. `docs/research/research_questions.md` oluşturulması
21. Temel Python proje ortamının ve test altyapısının hazırlanması

İlk oturumda model eğitimine veya kapsamlı frontend geliştirmesine geçilmez.

Öncelik, sağlam bir araştırma temeli ve sürdürülebilir bir yazılım mimarisi oluşturmaktır.

## 23. Git ve GitHub kuralları

```text
Kurallar:
- main dalına doğrudan push veya merge yapılmaz; Pull Request açılır.
- Her geliştirme için uygun bir feature branch oluşturulur.
- Testler (Verify + E2E) başarıyla geçmelidir.
- Commit kimliği depo sahibinin Git ayarlarından alınır.
- Co-Authored-By satırı eklenmez.
- Anahtar veya token hiçbir yere yazılmaz.
- Her küçük ve anlamlı değişiklikte commit + push yapılır.
- Conventional Commits standardı kullanılır.
- Mevcut kullanıcı değişiklikleri silinmez.
- Başarısız testler gizlenmez veya devre dışı bırakılmaz.
- GitHub bağlantısı yoksa yapılan işlemler ve bekleyen adımlar bildirilir.
```

**Çalışmalar ilk oturum görevlerinden başlatılır. Akademik özgünlük konusunda objektif, mühendislik kalitesi konusunda titiz davranılır.**

---

## Proje Özeti

| Özellik | Hedef |
|---|---|
| Proje adı | AirDraw AI |
| Zorluk | Orta-İleri / Akademik |
| Süre | 2–3 ay |
| Computer Vision | ✅ |
| Deep Learning | ✅ |
| Time Series | ✅ |
| Kendi veri setimiz | ✅ (sonraki aşama) |
| Kendi modelimiz | Araştırma hedefi |
| 3B görselleştirme | ✅ |
| Gerçek zamanlı uygulama | ✅ |
| Akademik makale | Hedefleniyor |
| GitHub portföyü | ✅ |
| LinkedIn demosu | ✅ |
