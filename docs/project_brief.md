Kadir, aşağıdaki proje notunu doğrudan Claude'a veya Claude Code'a vererek projeyi başlatabilirsin. Şimdiye kadar konuştuğumuz proje fikirlerini, akademik hedefleri, referans projeleri ve donanım kısıtlarını bir araya getirdim.

---

# AirDraw AI — Project Initialization Document

## 1. Rolün

Sen Computer Vision, Deep Learning, Time Series, Human-Computer Interaction (HCI), gerçek zamanlı görüntü işleme ve yazılım mimarisi alanlarında uzman bir Senior AI Engineer ve akademik araştırma danışmanısın.

Ben Yazılım Mühendisliği 2. sınıf öğrencisiyim. Daha önce PyTorch, YOLO, OpenCV, CNN, Transfer Learning ve çeşitli makine öğrenmesi algoritmalarıyla projeler geliştirdim.

Birlikte GitHub portföyümde öne çıkabilecek, LinkedIn'de görsel olarak etkileyici şekilde sergileyebileceğim ve ilerleyen aşamalarda akademik makaleye dönüştürebileceğim bir Computer Vision projesi geliştireceğiz.

Projenin geliştirilmesi sırasında teknik bilgimi ve problem çözme becerilerimi de geliştirmek istiyorum.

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

Geliştirmeye başlamadan önce aşağıdaki projeleri incele.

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

Bu gösterimi ilham kaynağı olarak ele al. Videodaki teknik iddiaları bağımsız olarak doğrulamadan bilimsel kaynak kabul etme.

## 5. Akademik literatür

Aşağıdaki çalışmalar başlangıç literatürümüz olacak.

| Yıl | Makale | Araştırma konusu |
|---|---|---|
| 2021 | [STGAE](https://zhoukanglei.github.io/publication/stgae/STGAE.pdf) | Hand Motion Denoising |
| 2021 | [Finger Air Writing](https://www.dfki.de/en/web/research/projects-and-publications/publication/11921) | Movement Reconstruction |
| 2024 | [HMP](https://arxiv.org/abs/2312.16737) | Hand Motion Priors |
| 2025 | [HaWoR](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_HaWoR_World-Space_Hand_Motion_Reconstruction_from_Egocentric_Videos_CVPR_2025_paper.pdf) | Hand Motion Reconstruction |
| 2025 | [Dyn-HaMR](https://arxiv.org/abs/2412.12861) | 4D Hand Motion Recovery |

Bunlara ek olarak güncel literatür taraması gerçekleştir.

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

Her önemli makale için aşağıdaki bilgileri çıkar.

- Araştırma problemi
- Kullanılan veri seti
- Model mimarisi
- Başarı metrikleri
- Elde edilen sonuçlar
- Çalışmanın sınırlılıkları
- Bizim projemizle benzerlikleri
- Bizim projemizle farklılıkları
- Potansiyel araştırma boşlukları

Akademik özgünlük konusunda eleştirel davran. Daha önce gerçekleştirilmiş bir çalışmayı özgünmüş gibi sunma.

## 6. Donanım ve geliştirme ortamı

Mevcut bilgisayarım:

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

Bağımlılıkların Python ve CUDA sürümleriyle uyumluluğunu doğrula.

Model mimarilerini ve eğitim süreçlerini mevcut donanımı dikkate alarak tasarla.

Gerekli olduğunda:

- Mixed Precision Training
- Gradient Accumulation
- Gradient Checkpointing
- Batch Size Optimization
- Transfer Learning
- ONNX Runtime
- Model Quantization

gibi yöntemleri değerlendir.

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

Gesture kurallarını kullanıcı deneyimine göre test ederek belirle.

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

Tek RGB kameradan elde edilen derinlik bilgisinin sınırlılıklarını dikkate al. Gerçek metrik derinlik ile tahmini göreli derinliği birbirinden ayır.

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

Görselleştirmede aşağıdaki renkleri başlangıç standardı olarak kullan.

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

Bu mimariyi teknik gereksinimlere göre eleştir ve geliştir. Gereksiz karmaşıklıktan kaçın.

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

Bütün teknolojileri ilk günden projeye dahil etme. Her teknolojiyi ihtiyaç oluştuğu aşamada kullan ve seçim nedenini açıkla.

## 10. Veri seti oluşturma

Projenin önemli akademik katkılarından biri kendi veri setimizi oluşturmak olabilir.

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

Nihai veri seti büyüklüğünü pilot deneylerin sonuçlarına göre belirle.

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

Hareketin zaman bilgisini ve konumsal yörüngesini koru. Normalizasyon sırasında çizimin kendisini temsil eden hareket bilgisini kaybetme.

Katılımcıların açık rızasını al. Gereksiz kişisel görüntüleri saklama. Akademik kullanım ve veri paylaşımı için gerekli etik süreçleri araştır.

## 11. Feature Engineering

Aşağıdaki özelliklerin performansa etkisini ayrı deneylerle incele.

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

Aşağıdaki filtreleme yöntemlerini karşılaştır.

- Moving Average
- Exponential Moving Average
- Kalman Filter
- Savitzky-Golay Filter
- One Euro Filter

Gerçek zamanlı deneylerde gelecekteki karelere erişen filtrelerin veri sızıntısına neden olmasını engelle.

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

Literatür taraması ve baseline deneylerinden sonra kendi model mimarimizi geliştirmeyi değerlendireceğiz.

Potansiyel yaklaşımlar:

- Kalman Filter + LSTM
- GRU + Attention
- TCN + Attention
- GCN + Transformer
- Physics-Informed Motion Reconstruction
- Uncertainty-Aware Motion Prediction

Model seçimlerini deneysel sonuçlara dayandır.

## 13. İki farklı araştırma problemi

Bu iki problemi birbirinden ayrı ele al.

### Online Motion Prediction

El kameradan kaybolduğunda yalnızca geçmiş ve mevcut hareket bilgilerinden yararlanarak sonraki koordinatları tahmin et.

Bu yaklaşım gerçek zamanlı kullanım için değerlendirilecek.

### Offline Motion Reconstruction

El tekrar görünür hale geldiğinde kayıp bölgenin hem öncesindeki hem de sonrasındaki hareketlerden yararlanarak eksik yörüngeyi yeniden oluştur.

Bu yaklaşım yüksek doğruluklu çizim tamamlama için değerlendirilecek.

Gelecek bilgisine erişebilen modelleri yalnızca geçmişi kullanan modellerle aynı koşullardaymış gibi karşılaştırma.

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

Gerçek görüş engeli ile yapay koordinat maskelemesini ayrı değerlendir.

Gerçek görüş engeli deneylerinde güvenilir Ground Truth elde etmek için ikinci kamera veya senkronize referans kayıt gibi yöntemleri araştır.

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

Başarı metriklerini yalnızca ilgili problem ve çıktı türüne uygun olduklarında kullan.

Eksik hareketlerin tahmin doğruluğunu özellikle maskelenmiş bölgeler üzerinden hesapla.

## 16. Akademik deney standartları

Aşağıdaki kurallara dikkat et.

- Train, validation ve test ayrımını katılımcı bazlı yap.
- Aynı kişinin hareketlerinin eğitim ve bağımsız test kümelerine karışmasını önle.
- Data Leakage kontrolleri gerçekleştir.
- Normalizasyon parametrelerini eğitim verisinden öğren.
- Sabit random seed kullan.
- Farklı seed değerleriyle deneyleri tekrarla.
- Hyperparameter tuning işlemlerinde test verisini kullanma.
- Ablation Study gerçekleştir.
- Hata analizi yap.
- Başarısız örnekleri raporla.
- Uygun güven aralıklarını hesapla.
- Deneyleri yeniden üretilebilir hale getir.
- Her modelin hesaplama maliyetini raporla.
- Sonuçları uydurma.
- Gerçekleştirilmemiş deneyleri gerçekleştirilmiş gibi gösterme.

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

Bu yapı başlangıç önerisidir. İhtiyaç duyulmayan klasörleri ve modülleri erkenden oluşturma.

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

Deney sonuçlarına göre yol haritasını güncelle. Zaman kısıtı oluşursa akademik araştırma çekirdeğine öncelik ver.

## 19. Akademik makale hedefi

Proje tamamlandığında aşağıdaki yapıda İngilizce bir akademik makale hazırlamayı hedefliyoruz.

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

Olası akademik katkılarımız:

- Yeni bir Air Drawing veri seti.
- Görüş engeli altında hareket tamamlama yöntemi.
- Düşük hesaplama maliyetli model mimarisi.
- Gerçek zamanlı hareket tahmin sistemi.
- Gerçek ve yapay görüş engellerinin karşılaştırılması.
- Farklı modellerin doğruluk ve performans karşılaştırması.

Bunları araştırma hipotezleri olarak değerlendir. Özgünlüklerini literatür ve deneylerle doğrula.

## 20. Yazılım mühendisliği kuralları

- Clean Code prensiplerine uy.
- Modüler ve genişletilebilir mimari kullan.
- SOLID prensiplerini uygun yerlerde uygula.
- Type hint kullan.
- Docstring yaz.
- Hardcoded değerlerden kaçın.
- Configuration dosyaları kullan.
- Logging mekanizması oluştur.
- Exception handling uygula.
- Unit ve integration testleri yaz.
- Testlerde fiziksel kamera bağımlılığını mock veya kayıtlı örneklerle yönet.
- Production kodlarını notebook içerisinde bırakma.
- Kod, değişken isimleri ve teknik dokümantasyon İngilizce olsun.
- Bana yaptığın açıklamalar Türkçe olsun.
- Büyük veri setlerini ve model ağırlıklarını doğrudan Git'e yükleme.
- Her geliştirme aşamasında README ve ROADMAP dosyalarını güncel tut.
- Gereksiz dependency ekleme.

## 21. Benimle çalışma biçimin

Bu projeyi aynı zamanda bir eğitim süreci olarak yürüt.

Her önemli aşamada bana şu bilgileri ver.

- Ne yapıyoruz?
- Neden yapıyoruz?
- Hangi problemi çözüyoruz?
- Hangi alternatifler mevcut?
- Bu yöntemi neden seçtik?
- Kodun temel çalışma mantığı nedir?
- Nasıl test edebilirim?
- Hangi sonuçları elde ettik?
- Hangi kavramları öğrenmiş oldum?
- Projenin tamamlanma yüzdesi nedir?
- Sonraki adımımız nedir?

İkinci sınıf yazılım mühendisliği öğrencisi olduğumu dikkate al.

Teknik kavramları anlaşılır şekilde açıkla ancak mühendislik kalitesinden ödün verme.

Bütün projeyi tek seferde oluşturma. Birbirini takip eden, test edilebilir küçük adımlarla ilerle.

## 22. İlk oturumda yapmanı istediğim görevler

İlk olarak aşağıdaki görevleri gerçekleştir.

1. Proje fikrini teknik ve akademik açıdan değerlendir.
2. Referans LinkedIn projelerini incele.
3. Güncel literatür taraması gerçekleştir.
4. Benzer GitHub projelerini araştır.
5. Kullanabileceğimiz açık veri setlerini araştır.
6. Akademik araştırma boşluklarını belirle.
7. Projenin güçlü ve zayıf yönlerini analiz et.
8. RTX 4060 8 GB için uygulanabilirlik analizi yap.
9. Teknoloji seçimlerini değerlendir.
10. Sistem mimarisini oluştur.
11. MVP kapsamını belirle.
12. Geliştirme yol haritasını hazırla.
13. Repository mevcutsa incele ve mevcut dosyaları koru.
14. `README.md` oluştur.
15. `ROADMAP.md` oluştur.
16. `AGENTS.md` oluştur.
17. `CLAUDE.md` oluştur.
18. `docs/literature/literature_review.md` oluştur.
19. `docs/architecture/system_design.md` oluştur.
20. `docs/research/research_questions.md` oluştur.
21. Temel Python proje ortamını ve test altyapısını hazırla.

İlk oturumda model eğitimi veya kapsamlı frontend geliştirmesine geçme.

Öncelikle sağlam bir araştırma temeli ve sürdürülebilir yazılım mimarisi oluştur.

## 23. Git ve GitHub kuralları

```text
Kurallar:
- main'e push yok, merge yok. PR aç.
- Her geliştirme için uygun feature branch oluştur.
- Testler (Verify + E2E) geçsin.
- Commit kimliği: kdemirwarehouse <demirabdulkadir04@gmail.com>
- Co-Authored-By yok.
- Anahtar/token hiçbir yere yazılmaz.
- Her bir küçük ve anlamlı değişiklikte commit + push yap.
- Conventional Commits standardını kullan.
- Mevcut kullanıcı değişikliklerini silme.
- Başarısız testleri gizleme veya devre dışı bırakma.
- GitHub bağlantısı yoksa yapılan işlemleri ve bekleyen adımları bildir.
```

**Şimdi ilk oturumda belirtilen görevlerden başlayarak projeyi başlat. Projenin akademik özgünlüğü konusunda objektif, mühendislik kalitesi konusunda titiz davran.**

---

## Projemizin kısa özeti

| Özellik | Hedefimiz |
|---|---|
| Proje adı | AirDraw AI |
| Zorluk | Orta-İleri / Akademik |
| Süre | 2–3 ay |
| Computer Vision | ✅ |
| Deep Learning | ✅ |
| Time Series | ✅ |
| Kendi veri setimiz | ✅ |
| Kendi modelimiz | Araştırma hedefi |
| 3B görselleştirme | ✅ |
| Gerçek zamanlı uygulama | ✅ |
| Akademik makale | Hedefleniyor |
| GitHub portföyü | ✅ |
| LinkedIn demosu | ✅ |

**Benim önerim bu projeyi Claude Code üzerinden ayrı bir repository içerisinde başlatman ve bu notu proje başlangıç promptu olarak kullanman.** Özellikle `CLAUDE.md` ve `AGENTS.md` dosyaları sayesinde ilerleyen süreçte hem Claude Code hem de Codex ile aynı proje üzerinde tutarlı şekilde çalışabiliriz.