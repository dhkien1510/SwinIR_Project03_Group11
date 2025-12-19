# **LAP 3**
## Xây dựng Ứng dụng Web Phục hồi Ảnh với SwinIR

**Đồ án**: Ứng dụng web xử lý ảnh sử dụng mô hình SwinIR (Swin Transformer for Image Restoration)
---

## Mục tiêu Bài tập

Xây dựng ứng dụng web hoàn chỉnh cho phép người dùng:
- **Tải ảnh lên** và xử lý bằng các mô hình AI tiên tiến
- **Chọn tác vụ** phục hồi ảnh phù hợp (Super Resolution, Denoising, JPEG CAR)
- **Xem kết quả** trực tiếp với so sánh trước/sau
- **Tải xuống** ảnh đã được xử lý

**Yêu cầu kỹ thuật**:
- Sử dụng Flask framework để xây dựng backend
- Tích hợp SwinIR models cho xử lý ảnh
- Thiết kế giao diện thân thiện, chuyên nghiệp
- Xử lý được nhiều định dạng ảnh (JPG, PNG, BMP, TIFF)

---

## Các Tính năng Đã triển khai

### 4 Tác vụ Xử lý Ảnh

| STT | Tác vụ | Mô tả | Model | Kết quả |
|-----|--------|-------|-------|---------|
| 1 | **Super Resolution** | Tăng độ phân giải ảnh lên 4 lần | BSRGAN (64.1 MB) | 4× độ phân giải gốc |
| 2 | **Color Denoising** | Khử nhiễu ảnh màu RGB | DFWB (116.8 MB) | Noise level: 25 |
| 3 | **Grayscale Denoising** | Khử nhiễu ảnh xám | DFWB (116.8 MB) | Noise level: 25 |
| 4 | **JPEG CAR** | Loại bỏ artifact do nén JPEG | GAN (97.9 MB) | JPEG quality: 40 |

### Khả năng Hệ thống

- **Xử lý nhanh**: 1-5 giây/ảnh (model đã cache)
- **Chất lượng cao**: Sử dụng kiến trúc Swin Transformer tiên tiến
- **Xem trước ảnh đã xử lý**: So sánh ảnh trước/sau với thống kê
- **Tải xuống dễ dàng**: Export ảnh PNG chất lượng cao

---

## Hướng dẫn Cài đặt & Chạy

### Yêu cầu Hệ thống

| Thành phần | Tối thiểu | Khuyến nghị |
|------------|-----------|-------------|
| **Python** | 3.8+ | 3.10+ (đã test trên 3.13.5) |
| **RAM** | 2 GB | 4 GB+ |
| **CPU** | 2 cores | 4+ cores |
| **Dung lượng** | 500 MB | 1 GB |
| **HĐH** | Windows/Linux/MacOS | Windows 10/11 |

### Bước 1: Clone Repository

```bash
git clone <repository-url>
cd MP-lap3
```

### Bước 2: Tạo Virtual Environment

```bash
cd web-app
python -m venv venv

# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Linux/MacOS
source venv/bin/activate
```

### Bước 3: Cài đặt Dependencies

```bash
pip install -r requirements.txt
```

**Các thư viện chính**:
- `Flask 3.1.2` - Web framework
- `PyTorch 2.9.1+cpu` - Deep learning framework
- `NumPy 2.1.3` - Xử lý mảng số (⚠️ Quan trọng: dùng đúng version này)
- `Pillow 12.0.0` - Đọc/ghi ảnh
- `opencv-python 4.12.0.88` - Xử lý ảnh
- `timm 1.0.22` - Model architectures

### Bước 4: Tải Pretrained Models ⚠️ QUAN TRỌNG

**Do giới hạn kích thước của GitHub, models KHÔNG được push lên repository.**

Bạn cần tải models về thủ công:

#### Cách 1: Tự động (Khuyến nghị)
```bash
# Chạy script tự động download
.\download-models.ps1
```

#### Cách 2: Thủ công
Tải 3 files sau và đặt vào `SwinIR/model_zoo/swinir/`:

1. [003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth) (64.1 MB)
2. [005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth) (117.2 MB)
3. [006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth](https://github.com/JingyunLiang/SwinIR/releases/download/v0.0/006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth) (98.1 MB)

📖 **Xem chi tiết**: [SwinIR/model_zoo/swinir/DOWNLOAD_MODELS.md](SwinIR/model_zoo/swinir/DOWNLOAD_MODELS.md)

### Bước 5: Chạy Ứng dụng

```bash
# Windows PowerShell (khuyến nghị)
.\run.ps1

# Hoặc chạy trực tiếp
python app.py
```

**Truy cập tại**: http://localhost:5000

---

## Cấu trúc Project

```
MP-lap3/                              # Thư mục gốc project
├── web-app/                          # Ứng dụng Flask
│   ├── app.py                        # Flask backend (136 dòng)
│   ├── inference.py                  # Module tích hợp SwinIR (220 dòng)
│   ├── requirements.txt              # Danh sách thư viện Python
│   ├── run.ps1                       # Script khởi chạy Windows
│   ├── README.md                     # Hướng dẫn chi tiết ứng dụng
│   ├── MO_TA_UNG_DUNG.md            # Phân tích kỹ thuật chi tiết
│   ├── templates/
│   │   └── index.html               # Giao diện chính (377 dòng)
│   ├── static/
│   │   ├── style.css                # CSS styling (959 dòng)
│   │   └── script.js                # JavaScript logic (273 dòng)
│   ├── uploads/                      # Thư mục lưu ảnh tải lên tạm
│   ├── outputs/                      # Thư mục lưu ảnh đã xử lý
│   └── venv/                         # Python virtual environment
│
├── SwinIR/                           # Thư viện SwinIR gốc
│   ├── models/
│   │   └── network_swinir.py        # Kiến trúc mạng SwinIR
│   ├── model_zoo/swinir/            # Pretrained model weights
│   │   ├── 003_realSR_*.pth         # Model Super Resolution
│   │   ├── 005_colorDN_*.pth        # Model Color Denoising
│   │   └── 006_CAR_*.pth            # Model JPEG CAR
│   ├── utils/
│   │   └── util_calculate_psnr_ssim.py  # Tính PSNR/SSIM
│   └── testsets/                     # Bộ test ảnh chuẩn
│
├── questions/
│   └── questions.md                  # Câu hỏi bài tập LAP3 (4 levels)
│
├── uploads/                          # Ảnh test upload
├── paper.pdf                         # Paper SwinIR gốc (ICCV 2021)
├── .gitignore                        # Git ignore file
└── README.md                         # File này - Tổng quan project
```

---

## Hướng dẫn Sử dụng

### Quy trình Xử lý Ảnh

**Bước 1: Tải ảnh lên**
- Kéo thả hoặc click để chọn ảnh
- Định dạng hỗ trợ: JPG, PNG, BMP, TIFF
- Kích thước khuyến nghị: < 5 MB (với CPU)

**Bước 2: Chọn tác vụ**
- Chọn 1 trong 4 tác vụ có sẵn
- Mỗi tác vụ có thông số tối ưu riêng

**Bước 3: Xử lý ảnh**
- Nhấn nút "Xử lý ảnh"
- Chờ 1-5 giây (hiển thị progress bar)
- Xem trước kết quả real-time

**Bước 4: Xem kết quả**
- So sánh ảnh trước/sau side-by-side
- Kiểm tra thống kê xử lý
- Preview ở kích thước gốc

**Bước 5: Tải xuống**
- Click nút download
- Ảnh được lưu dạng PNG
- Giữ nguyên chất lượng tối đa

### Thông số Hiện tại

**Lưu ý**: Phiên bản hiện tại sử dụng tham số cố định:
- **Noise level**: 25 (chỉ có model này)
- **JPEG quality**: 40 (chỉ có model này)

---

## Thông số Kỹ thuật

### Hiệu suất

- **Cold Start**: ~3-5 giây (lần đầu load model)
- **Cached Processing**: ~1-2 giây (các lần sau)
- **Memory Usage**: 300 MB → 1.5 GB (khi xử lý)
- **Độ phân giải hỗ trợ**: Lên đến 4K (4096×4096)

### Chi tiết Models

| Model | Kiến trúc | Parameters | Phương pháp train |
|-------|-----------|------------|-------------------|
| Real SR | SwinIR-M (window=8, depth=6) | ~11M | BSRGAN + GAN |
| Color DN | SwinIR-M (window=8, depth=6) | ~11M | DFWB dataset |
| Gray DN | SwinIR-M (window=8, depth=6) | ~11M | DFWB dataset |
| JPEG CAR | SwinIR-M (window=7, depth=6) | ~11M | Synthetic + GAN |

### Công nghệ Sử dụng

**Backend**:
- Flask 3.1.2 - Web framework
- PyTorch 2.9.1 - Deep learning
- Lazy loading pattern - Tối ưu memory

**Frontend**:
- HTML5 + CSS3 + Vanilla JavaScript
- Dark theme responsive design
- SVG icons, Gradient effects

**AI Models**:
- Swin Transformer - Self-attention architecture
- Pretrained weights - Transfer learning
- CPU inference - Không cần GPU

---

## 🐛 Xử lý Lỗi Thường gặp

### 1. Lỗi Model Not Found
```bash
# Kiểm tra models có tồn tại
ls ../SwinIR/model_zoo/swinir/

# Phải thấy 3 files:
# 003_realSR_BSRGAN_DFO_s64w8_SwinIR-M_x4_GAN.pth
# 005_colorDN_DFWB_s128w8_SwinIR-M_noise25.pth
# 006_CAR_DFWB_s126w7_SwinIR-M_jpeg40.pth
```

### 2. Lỗi NumPy Compatibility
**Nguyên nhân**: NumPy 2.2.6 experimental không tương thích với PyTorch
**Giải pháp**:
```bash
pip install numpy==2.1.3 --force-reinstall
```

### 3. Lỗi Out of Memory
**Triệu chứng**: Ứng dụng crash khi xử lý ảnh lớn
**Giải pháp**:
- Giảm kích thước ảnh đầu vào (< 2 MB với CPU)
- Đóng các ứng dụng khác
- Tăng RAM nếu có thể

### 4. Xử lý Chậm
**Giải thích**:
- Lần đầu: 3-5 giây (load model vào RAM)
- Các lần sau: 1-2 giây (model đã cache)
- CPU chậm hơn GPU là bình thường

### 5. Lỗi Import Module
```bash
# Cài lại toàn bộ dependencies
pip install -r requirements.txt --force-reinstall
```

### Bật Debug Mode

Chỉnh sửa file `web-app/app.py`:
```python
app.run(host='0.0.0.0', port=5000, debug=True)
```

---

## Hạn chế Hiện tại

1. **Tham số cố định**: Chỉ có models với noise=25 và jpeg=40
2. **Chỉ CPU**: Chưa cấu hình GPU acceleration
3. **Xử lý đơn**: Chưa hỗ trợ batch processing
4. **Không lưu lịch sử**: Ảnh đã xử lý không lưu vĩnh viễn
5. **Chỉ local**: Chưa cấu hình cho production

---

## Tài liệu Tham khảo

### Tài liệu Project
- **[web-app/README.md](web-app/README.md)** - Hướng dẫn chi tiết ứng dụng

### Paper & Repository gốc
- **SwinIR Paper**: "SwinIR: Image Restoration Using Swin Transformer" (ICCV 2021)
- **GitHub**: [JingyunLiang/SwinIR](https://github.com/JingyunLiang/SwinIR)
- **Paper PDF**: Xem `paper.pdf` trong project

---

## License

Dự án này được thực hiện cho mục đích học tập.  
SwinIR models tuân theo license của repository gốc.

---


/kaggle/working/KAIR
/usr/local/lib/python3.11/dist-packages/torch/distributed/launch.py:208: FutureWarning: The module torch.distributed.launch is deprecated
and will be removed in future. Use torchrun.
Note that --use-env is set by default in torchrun.
If your script expects `--local-rank` argument to be set, please
change it to read from `os.environ['LOCAL_RANK']` instead. See 
https://pytorch.org/docs/stable/distributed.html#launch-utility for 
further instructions

  main()
W1212 11:46:09.026000 494 torch/distributed/run.py:792] 
W1212 11:46:09.026000 494 torch/distributed/run.py:792] *****************************************
W1212 11:46:09.026000 494 torch/distributed/run.py:792] Setting OMP_NUM_THREADS environment variable for each process to be 1 in default, to avoid your system being overloaded, please further tune the variable for optimal performance in your application as needed. 
W1212 11:46:09.026000 494 torch/distributed/run.py:792] *****************************************
export CUDA_VISIBLE_DEVICES=0,1
number of GPUs is: 2
export CUDA_VISIBLE_DEVICES=0,1
number of GPUs is: 2
LogHandlers setup!
25-12-12 11:46:11.146 :   task: swinir_xray_finetune_x4
  model: plain
  gpu_ids: [0, 1]
  dist: True
  scale: 4
  n_channels: 3
  path:[
    root: results
    pretrain_network_g: model_zoo/001_classicalSR_DIV2K_s48w8_SwinIR-M_x4.pth
    task: results/swinir_xray_finetune_x4
    log: results/swinir_xray_finetune_x4
    options: results/swinir_xray_finetune_x4/options
    models: results/swinir_xray_finetune_x4/models
    images: results/swinir_xray_finetune_x4/images
    pretrained_netG: results/swinir_xray_finetune_x4/models/500_G.pth
    pretrained_netE: results/swinir_xray_finetune_x4/models/500_E.pth
    pretrained_optimizerG: None
  ]
  datasets:[
    train:[
      name: train_dataset
      dataset_type: sr
      dataroot_H: trainsets/trainH
      dataroot_L: trainsets/trainL
      H_size: 256
      dataloader_shuffle: True
      dataloader_num_workers: 4
      dataloader_batch_size: 4
      phase: train
      scale: 4
      n_channels: 3
    ]
    test:[
      name: val_dataset
      dataset_type: sr
      dataroot_H: valsets/trainH
      dataroot_L: valsets/trainL
      phase: test
      scale: 4
      n_channels: 3
    ]
  ]
  netG:[
    net_type: swinir
    upscale: 4
    in_chans: 3
    img_size: 64
    window_size: 8
    img_range: 1.0
    depths: [6, 6, 6, 6, 6, 6]
    embed_dim: 180
    num_heads: [6, 6, 6, 6, 6, 6]
    mlp_ratio: 2
    upsampler: pixelshuffle
    resi_connection: 1conv
    init_type: default
    scale: 4
  ]
  train:[
    G_lossfn_type: l1
    G_lossfn_weight: 1.0
    E_decay: 0.999
    G_optimizer_type: adam
    G_optimizer_lr: 0.0001
    G_scheduler_type: MultiStepLR
    G_scheduler_milestones: [5000, 10000, 15000, 20000]
    G_scheduler_gamma: 0.5
    checkpoint_test: 500
    checkpoint_save: 500
    checkpoint_print: 50
    F_feature_layer: 34
    F_weights: 1.0
    F_lossfn_type: l1
    F_use_input_norm: True
    F_use_range_norm: False
    G_optimizer_betas: [0.9, 0.999]
    G_scheduler_restart_weights: 1
    G_optimizer_wd: 0
    G_optimizer_reuse: False
    G_param_strict: True
    E_param_strict: True
  ]
  opt_path: options/swinir_xray_final.json
  is_train: True
  merge_bn: False
  merge_bn_startpoint: -1
  find_unused_parameters: False
  use_static_graph: False
  num_gpu: 2
  rank: 0
  world_size: 2

Random seed: 5943
Dataset [DatasetSR - train_dataset] is created.
25-12-12 11:46:11.165 : Number of train images: 3,066, iters: 767
Dataset [DatasetSR - val_dataset] is created.
Random seed: 5735
Dataset [DatasetSR - train_dataset] is created.
Dataset [DatasetSR - val_dataset] is created.
/usr/local/lib/python3.11/dist-packages/pydantic/_internal/_generate_schema.py:2249: UnsupportedFieldAttributeWarning: The 'repr' attribute with value False was provided to the `Field()` function, which has no effect in the context it was used. 'repr' is field-specific metadata, and can only be attached to a model field using `Annotated` metadata or by assignment. This may have happened because an `Annotated` type alias using the `type` statement was used, or if the `Field()` function was attached to a single member of a union type.
  warnings.warn(
/usr/local/lib/python3.11/dist-packages/pydantic/_internal/_generate_schema.py:2249: UnsupportedFieldAttributeWarning: The 'frozen' attribute with value True was provided to the `Field()` function, which has no effect in the context it was used. 'frozen' is field-specific metadata, and can only be attached to a model field using `Annotated` metadata or by assignment. This may have happened because an `Annotated` type alias using the `type` statement was used, or if the `Field()` function was attached to a single member of a union type.
  warnings.warn(
/usr/local/lib/python3.11/dist-packages/pydantic/_internal/_generate_schema.py:2249: UnsupportedFieldAttributeWarning: The 'repr' attribute with value False was provided to the `Field()` function, which has no effect in the context it was used. 'repr' is field-specific metadata, and can only be attached to a model field using `Annotated` metadata or by assignment. This may have happened because an `Annotated` type alias using the `type` statement was used, or if the `Field()` function was attached to a single member of a union type.
  warnings.warn(
/usr/local/lib/python3.11/dist-packages/pydantic/_internal/_generate_schema.py:2249: UnsupportedFieldAttributeWarning: The 'frozen' attribute with value True was provided to the `Field()` function, which has no effect in the context it was used. 'frozen' is field-specific metadata, and can only be attached to a model field using `Annotated` metadata or by assignment. This may have happened because an `Annotated` type alias using the `type` statement was used, or if the `Field()` function was attached to a single member of a union type.
  warnings.warn(
/usr/local/lib/python3.11/dist-packages/timm/models/layers/__init__.py:48: FutureWarning: Importing from timm.models.layers is deprecated, please import via timm.layers
  warnings.warn(f"Importing from {__name__} is deprecated, please import via timm.layers", FutureWarning)
/usr/local/lib/python3.11/dist-packages/torch/functional.py:539: UserWarning: torch.meshgrid: in an upcoming release, it will be required to pass the indexing argument. (Triggered internally at /pytorch/aten/src/ATen/native/TensorShape.cpp:3637.)
  return _VF.meshgrid(tensors, **kwargs)  # type: ignore[attr-defined]
/usr/local/lib/python3.11/dist-packages/timm/models/layers/__init__.py:48: FutureWarning: Importing from timm.models.layers is deprecated, please import via timm.layers
  warnings.warn(f"Importing from {__name__} is deprecated, please import via timm.layers", FutureWarning)
/usr/local/lib/python3.11/dist-packages/torch/functional.py:539: UserWarning: torch.meshgrid: in an upcoming release, it will be required to pass the indexing argument. (Triggered internally at /pytorch/aten/src/ATen/native/TensorShape.cpp:3637.)
  return _VF.meshgrid(tensors, **kwargs)  # type: ignore[attr-defined]
Pass this initialization! Initialization was done during network definition!
Pass this initialization! Initialization was done during network definition!
Pass this initialization! Initialization was done during network definition!
Pass this initialization! Initialization was done during network definition!
Training model [ModelPlain] is created.
Loading model for G [results/swinir_xray_finetune_x4/models/500_G.pth] ...
Training model [ModelPlain] is created.
Loading model for G [results/swinir_xray_finetune_x4/models/500_G.pth] ...
Loading model for E [results/swinir_xray_finetune_x4/models/500_E.pth] ...
Loading model for E [results/swinir_xray_finetune_x4/models/500_E.pth] ...
25-12-12 11:46:15.303 : 
Networks name: SwinIR
Params number: 11900199
Net structure:
SwinIR(
  (conv_first): Conv2d(3, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
  (patch_embed): PatchEmbed(
    (norm): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
  )
  (patch_unembed): PatchUnEmbed()
  (pos_drop): Dropout(p=0.0, inplace=False)
  (layers): ModuleList(
    (0): RSTB(
      (residual_group): BasicLayer(
        dim=180, input_resolution=(64, 64), depth=6
        (blocks): ModuleList(
          (0): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): Identity()
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (1): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.003)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (2): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.006)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (3): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.009)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (4): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.011)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (5): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.014)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
        )
      )
      (conv): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
      (patch_embed): PatchEmbed()
      (patch_unembed): PatchUnEmbed()
    )
    (1): RSTB(
      (residual_group): BasicLayer(
        dim=180, input_resolution=(64, 64), depth=6
        (blocks): ModuleList(
          (0): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.017)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (1): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.020)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (2): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.023)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (3): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.026)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (4): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.029)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (5): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.031)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
        )
      )
      (conv): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
      (patch_embed): PatchEmbed()
      (patch_unembed): PatchUnEmbed()
    )
    (2): RSTB(
      (residual_group): BasicLayer(
        dim=180, input_resolution=(64, 64), depth=6
        (blocks): ModuleList(
          (0): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.034)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (1): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.037)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (2): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.040)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (3): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.043)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (4): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.046)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (5): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.049)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
        )
      )
      (conv): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
      (patch_embed): PatchEmbed()
      (patch_unembed): PatchUnEmbed()
    )
    (3): RSTB(
      (residual_group): BasicLayer(
        dim=180, input_resolution=(64, 64), depth=6
        (blocks): ModuleList(
          (0): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.051)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (1): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.054)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (2): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.057)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (3): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.060)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (4): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.063)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (5): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.066)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
        )
      )
      (conv): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
      (patch_embed): PatchEmbed()
      (patch_unembed): PatchUnEmbed()
    )
    (4): RSTB(
      (residual_group): BasicLayer(
        dim=180, input_resolution=(64, 64), depth=6
        (blocks): ModuleList(
          (0): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.069)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (1): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.071)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (2): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.074)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (3): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.077)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (4): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.080)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (5): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.083)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
        )
      )
      (conv): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
      (patch_embed): PatchEmbed()
      (patch_unembed): PatchUnEmbed()
    )
    (5): RSTB(
      (residual_group): BasicLayer(
        dim=180, input_resolution=(64, 64), depth=6
        (blocks): ModuleList(
          (0): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.086)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (1): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.089)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (2): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.091)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (3): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.094)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (4): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=0, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.097)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
          (5): SwinTransformerBlock(
            dim=180, input_resolution=(64, 64), num_heads=6, window_size=8, shift_size=4, mlp_ratio=2
            (norm1): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (attn): WindowAttention(
              dim=180, window_size=(8, 8), num_heads=6
              (qkv): Linear(in_features=180, out_features=540, bias=True)
              (attn_drop): Dropout(p=0.0, inplace=False)
              (proj): Linear(in_features=180, out_features=180, bias=True)
              (proj_drop): Dropout(p=0.0, inplace=False)
              (softmax): Softmax(dim=-1)
            )
            (drop_path): DropPath(drop_prob=0.100)
            (norm2): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
            (mlp): Mlp(
              (fc1): Linear(in_features=180, out_features=360, bias=True)
              (act): GELU(approximate='none')
              (fc2): Linear(in_features=360, out_features=180, bias=True)
              (drop): Dropout(p=0.0, inplace=False)
            )
          )
        )
      )
      (conv): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
      (patch_embed): PatchEmbed()
      (patch_unembed): PatchUnEmbed()
    )
  )
  (norm): LayerNorm((180,), eps=1e-05, elementwise_affine=True)
  (conv_after_body): Conv2d(180, 180, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
  (conv_before_upsample): Sequential(
    (0): Conv2d(180, 64, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
    (1): LeakyReLU(negative_slope=0.01, inplace=True)
  )
  (upsample): Upsample(
    (0): Conv2d(64, 256, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
    (1): PixelShuffle(upscale_factor=2)
    (2): Conv2d(64, 256, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
    (3): PixelShuffle(upscale_factor=2)
  )
  (conv_last): Conv2d(64, 3, kernel_size=(3, 3), stride=(1, 1), padding=(1, 1))
)

25-12-12 11:46:15.447 : 
 |  mean  |  min   |  max   |  std   || shape               
 | -0.000 | -0.195 |  0.195 |  0.112 | torch.Size([180, 3, 3, 3]) || conv_first.weight
 |  0.005 | -0.192 |  0.189 |  0.111 | torch.Size([180]) || conv_first.bias
 |  1.001 |  0.997 |  1.023 |  0.002 | torch.Size([180]) || patch_embed.norm.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || patch_embed.norm.bias
 |  0.999 |  0.995 |  1.001 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.0.norm1.weight
 | -0.000 | -0.007 |  0.005 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.0.norm1.bias
 | -0.000 | -0.067 |  0.066 |  0.020 | torch.Size([225, 6]) || layers.0.residual_group.blocks.0.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.0.residual_group.blocks.0.attn.relative_position_index
 |  0.000 | -0.081 |  0.095 |  0.020 | torch.Size([540, 180]) || layers.0.residual_group.blocks.0.attn.qkv.weight
 |  0.000 | -0.009 |  0.010 |  0.002 | torch.Size([540]) || layers.0.residual_group.blocks.0.attn.qkv.bias
 |  0.000 | -0.084 |  0.074 |  0.020 | torch.Size([180, 180]) || layers.0.residual_group.blocks.0.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.0.attn.proj.bias
 |  1.000 |  0.996 |  1.006 |  0.002 | torch.Size([180]) || layers.0.residual_group.blocks.0.norm2.weight
 | -0.000 | -0.005 |  0.005 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.0.norm2.bias
 | -0.000 | -0.083 |  0.089 |  0.020 | torch.Size([360, 180]) || layers.0.residual_group.blocks.0.mlp.fc1.weight
 | -0.000 | -0.008 |  0.005 |  0.001 | torch.Size([360]) || layers.0.residual_group.blocks.0.mlp.fc1.bias
 |  0.000 | -0.081 |  0.089 |  0.020 | torch.Size([180, 360]) || layers.0.residual_group.blocks.0.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.0.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.0.residual_group.blocks.1.attn_mask
 |  0.999 |  0.995 |  1.002 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.1.norm1.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.1.norm1.bias
 |  0.000 | -0.090 |  0.064 |  0.020 | torch.Size([225, 6]) || layers.0.residual_group.blocks.1.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.0.residual_group.blocks.1.attn.relative_position_index
 |  0.000 | -0.094 |  0.082 |  0.020 | torch.Size([540, 180]) || layers.0.residual_group.blocks.1.attn.qkv.weight
 |  0.000 | -0.016 |  0.014 |  0.004 | torch.Size([540]) || layers.0.residual_group.blocks.1.attn.qkv.bias
 |  0.000 | -0.099 |  0.078 |  0.020 | torch.Size([180, 180]) || layers.0.residual_group.blocks.1.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.1.attn.proj.bias
 |  1.000 |  0.993 |  1.013 |  0.002 | torch.Size([180]) || layers.0.residual_group.blocks.1.norm2.weight
 | -0.000 | -0.003 |  0.009 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.1.norm2.bias
 |  0.000 | -0.085 |  0.097 |  0.020 | torch.Size([360, 180]) || layers.0.residual_group.blocks.1.mlp.fc1.weight
 |  0.000 | -0.004 |  0.006 |  0.001 | torch.Size([360]) || layers.0.residual_group.blocks.1.mlp.fc1.bias
 |  0.000 | -0.086 |  0.079 |  0.020 | torch.Size([180, 360]) || layers.0.residual_group.blocks.1.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.1.mlp.fc2.bias
 |  0.999 |  0.993 |  1.002 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.2.norm1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.2.norm1.bias
 | -0.002 | -0.061 |  0.070 |  0.020 | torch.Size([225, 6]) || layers.0.residual_group.blocks.2.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.0.residual_group.blocks.2.attn.relative_position_index
 |  0.000 | -0.090 |  0.090 |  0.020 | torch.Size([540, 180]) || layers.0.residual_group.blocks.2.attn.qkv.weight
 |  0.000 | -0.009 |  0.010 |  0.003 | torch.Size([540]) || layers.0.residual_group.blocks.2.attn.qkv.bias
 |  0.000 | -0.088 |  0.085 |  0.020 | torch.Size([180, 180]) || layers.0.residual_group.blocks.2.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.2.attn.proj.bias
 |  1.000 |  0.995 |  1.006 |  0.002 | torch.Size([180]) || layers.0.residual_group.blocks.2.norm2.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.2.norm2.bias
 |  0.000 | -0.078 |  0.081 |  0.020 | torch.Size([360, 180]) || layers.0.residual_group.blocks.2.mlp.fc1.weight
 | -0.000 | -0.005 |  0.004 |  0.001 | torch.Size([360]) || layers.0.residual_group.blocks.2.mlp.fc1.bias
 |  0.000 | -0.094 |  0.084 |  0.020 | torch.Size([180, 360]) || layers.0.residual_group.blocks.2.mlp.fc2.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.2.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.0.residual_group.blocks.3.attn_mask
 |  0.999 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.3.norm1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.3.norm1.bias
 | -0.000 | -0.068 |  0.073 |  0.020 | torch.Size([225, 6]) || layers.0.residual_group.blocks.3.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.0.residual_group.blocks.3.attn.relative_position_index
 | -0.000 | -0.086 |  0.092 |  0.020 | torch.Size([540, 180]) || layers.0.residual_group.blocks.3.attn.qkv.weight
 |  0.000 | -0.011 |  0.010 |  0.003 | torch.Size([540]) || layers.0.residual_group.blocks.3.attn.qkv.bias
 |  0.000 | -0.085 |  0.082 |  0.020 | torch.Size([180, 180]) || layers.0.residual_group.blocks.3.attn.proj.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.3.attn.proj.bias
 |  1.000 |  0.994 |  1.010 |  0.002 | torch.Size([180]) || layers.0.residual_group.blocks.3.norm2.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.3.norm2.bias
 | -0.000 | -0.080 |  0.091 |  0.020 | torch.Size([360, 180]) || layers.0.residual_group.blocks.3.mlp.fc1.weight
 | -0.000 | -0.008 |  0.005 |  0.001 | torch.Size([360]) || layers.0.residual_group.blocks.3.mlp.fc1.bias
 |  0.000 | -0.083 |  0.083 |  0.020 | torch.Size([180, 360]) || layers.0.residual_group.blocks.3.mlp.fc2.weight
 |  0.000 | -0.005 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.3.mlp.fc2.bias
 |  0.999 |  0.996 |  1.004 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.4.norm1.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.4.norm1.bias
 | -0.001 | -0.059 |  0.063 |  0.020 | torch.Size([225, 6]) || layers.0.residual_group.blocks.4.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.0.residual_group.blocks.4.attn.relative_position_index
 | -0.000 | -0.090 |  0.087 |  0.020 | torch.Size([540, 180]) || layers.0.residual_group.blocks.4.attn.qkv.weight
 | -0.000 | -0.009 |  0.010 |  0.002 | torch.Size([540]) || layers.0.residual_group.blocks.4.attn.qkv.bias
 | -0.000 | -0.092 |  0.076 |  0.020 | torch.Size([180, 180]) || layers.0.residual_group.blocks.4.attn.proj.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.4.attn.proj.bias
 |  1.000 |  0.994 |  1.006 |  0.002 | torch.Size([180]) || layers.0.residual_group.blocks.4.norm2.weight
 |  0.000 | -0.005 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.4.norm2.bias
 | -0.000 | -0.088 |  0.098 |  0.020 | torch.Size([360, 180]) || layers.0.residual_group.blocks.4.mlp.fc1.weight
 | -0.000 | -0.008 |  0.005 |  0.001 | torch.Size([360]) || layers.0.residual_group.blocks.4.mlp.fc1.bias
 | -0.000 | -0.089 |  0.095 |  0.020 | torch.Size([180, 360]) || layers.0.residual_group.blocks.4.mlp.fc2.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.4.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.0.residual_group.blocks.5.attn_mask
 |  0.999 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.5.norm1.weight
 |  0.000 | -0.002 |  0.004 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.5.norm1.bias
 | -0.000 | -0.067 |  0.062 |  0.020 | torch.Size([225, 6]) || layers.0.residual_group.blocks.5.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.0.residual_group.blocks.5.attn.relative_position_index
 | -0.000 | -0.087 |  0.077 |  0.020 | torch.Size([540, 180]) || layers.0.residual_group.blocks.5.attn.qkv.weight
 |  0.000 | -0.013 |  0.012 |  0.003 | torch.Size([540]) || layers.0.residual_group.blocks.5.attn.qkv.bias
 |  0.000 | -0.092 |  0.089 |  0.020 | torch.Size([180, 180]) || layers.0.residual_group.blocks.5.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.5.attn.proj.bias
 |  1.000 |  0.997 |  1.010 |  0.002 | torch.Size([180]) || layers.0.residual_group.blocks.5.norm2.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.5.norm2.bias
 |  0.000 | -0.088 |  0.089 |  0.020 | torch.Size([360, 180]) || layers.0.residual_group.blocks.5.mlp.fc1.weight
 |  0.000 | -0.007 |  0.005 |  0.002 | torch.Size([360]) || layers.0.residual_group.blocks.5.mlp.fc1.bias
 |  0.000 | -0.087 |  0.083 |  0.020 | torch.Size([180, 360]) || layers.0.residual_group.blocks.5.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.0.residual_group.blocks.5.mlp.fc2.bias
 | -0.000 | -0.041 |  0.048 |  0.014 | torch.Size([180, 180, 3, 3]) || layers.0.conv.weight
 |  0.002 | -0.026 |  0.023 |  0.014 | torch.Size([180]) || layers.0.conv.bias
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.0.norm1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.0.norm1.bias
 | -0.000 | -0.062 |  0.066 |  0.020 | torch.Size([225, 6]) || layers.1.residual_group.blocks.0.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.1.residual_group.blocks.0.attn.relative_position_index
 | -0.000 | -0.082 |  0.088 |  0.020 | torch.Size([540, 180]) || layers.1.residual_group.blocks.0.attn.qkv.weight
 |  0.000 | -0.007 |  0.007 |  0.002 | torch.Size([540]) || layers.1.residual_group.blocks.0.attn.qkv.bias
 |  0.000 | -0.101 |  0.080 |  0.020 | torch.Size([180, 180]) || layers.1.residual_group.blocks.0.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.0.attn.proj.bias
 |  1.000 |  0.996 |  1.006 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.0.norm2.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.0.norm2.bias
 | -0.000 | -0.084 |  0.084 |  0.020 | torch.Size([360, 180]) || layers.1.residual_group.blocks.0.mlp.fc1.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([360]) || layers.1.residual_group.blocks.0.mlp.fc1.bias
 | -0.000 | -0.085 |  0.088 |  0.020 | torch.Size([180, 360]) || layers.1.residual_group.blocks.0.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.0.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.1.residual_group.blocks.1.attn_mask
 |  0.999 |  0.997 |  1.001 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.1.norm1.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.1.norm1.bias
 | -0.000 | -0.065 |  0.074 |  0.021 | torch.Size([225, 6]) || layers.1.residual_group.blocks.1.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.1.residual_group.blocks.1.attn.relative_position_index
 | -0.000 | -0.100 |  0.096 |  0.020 | torch.Size([540, 180]) || layers.1.residual_group.blocks.1.attn.qkv.weight
 | -0.000 | -0.012 |  0.012 |  0.003 | torch.Size([540]) || layers.1.residual_group.blocks.1.attn.qkv.bias
 | -0.000 | -0.074 |  0.078 |  0.020 | torch.Size([180, 180]) || layers.1.residual_group.blocks.1.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.1.attn.proj.bias
 |  1.000 |  0.995 |  1.010 |  0.002 | torch.Size([180]) || layers.1.residual_group.blocks.1.norm2.weight
 | -0.000 | -0.004 |  0.005 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.1.norm2.bias
 | -0.000 | -0.086 |  0.078 |  0.020 | torch.Size([360, 180]) || layers.1.residual_group.blocks.1.mlp.fc1.weight
 |  0.000 | -0.006 |  0.004 |  0.001 | torch.Size([360]) || layers.1.residual_group.blocks.1.mlp.fc1.bias
 |  0.000 | -0.088 |  0.082 |  0.020 | torch.Size([180, 360]) || layers.1.residual_group.blocks.1.mlp.fc2.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.1.mlp.fc2.bias
 |  0.999 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.2.norm1.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.2.norm1.bias
 | -0.001 | -0.062 |  0.055 |  0.020 | torch.Size([225, 6]) || layers.1.residual_group.blocks.2.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.1.residual_group.blocks.2.attn.relative_position_index
 |  0.000 | -0.090 |  0.088 |  0.020 | torch.Size([540, 180]) || layers.1.residual_group.blocks.2.attn.qkv.weight
 |  0.000 | -0.009 |  0.008 |  0.002 | torch.Size([540]) || layers.1.residual_group.blocks.2.attn.qkv.bias
 | -0.000 | -0.084 |  0.073 |  0.020 | torch.Size([180, 180]) || layers.1.residual_group.blocks.2.attn.proj.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.2.attn.proj.bias
 |  1.000 |  0.995 |  1.008 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.2.norm2.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.2.norm2.bias
 | -0.000 | -0.082 |  0.086 |  0.020 | torch.Size([360, 180]) || layers.1.residual_group.blocks.2.mlp.fc1.weight
 | -0.000 | -0.005 |  0.004 |  0.001 | torch.Size([360]) || layers.1.residual_group.blocks.2.mlp.fc1.bias
 | -0.000 | -0.087 |  0.086 |  0.020 | torch.Size([180, 360]) || layers.1.residual_group.blocks.2.mlp.fc2.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.2.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.1.residual_group.blocks.3.attn_mask
 |  1.000 |  0.995 |  1.002 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.3.norm1.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.3.norm1.bias
 | -0.001 | -0.069 |  0.065 |  0.020 | torch.Size([225, 6]) || layers.1.residual_group.blocks.3.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.1.residual_group.blocks.3.attn.relative_position_index
 |  0.000 | -0.080 |  0.084 |  0.020 | torch.Size([540, 180]) || layers.1.residual_group.blocks.3.attn.qkv.weight
 | -0.000 | -0.011 |  0.012 |  0.003 | torch.Size([540]) || layers.1.residual_group.blocks.3.attn.qkv.bias
 | -0.000 | -0.081 |  0.076 |  0.020 | torch.Size([180, 180]) || layers.1.residual_group.blocks.3.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.3.attn.proj.bias
 |  1.000 |  0.992 |  1.011 |  0.002 | torch.Size([180]) || layers.1.residual_group.blocks.3.norm2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.3.norm2.bias
 | -0.000 | -0.082 |  0.083 |  0.020 | torch.Size([360, 180]) || layers.1.residual_group.blocks.3.mlp.fc1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([360]) || layers.1.residual_group.blocks.3.mlp.fc1.bias
 |  0.000 | -0.086 |  0.089 |  0.020 | torch.Size([180, 360]) || layers.1.residual_group.blocks.3.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.3.mlp.fc2.bias
 |  0.999 |  0.997 |  1.002 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.4.norm1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.4.norm1.bias
 | -0.000 | -0.069 |  0.067 |  0.020 | torch.Size([225, 6]) || layers.1.residual_group.blocks.4.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.1.residual_group.blocks.4.attn.relative_position_index
 |  0.000 | -0.089 |  0.086 |  0.020 | torch.Size([540, 180]) || layers.1.residual_group.blocks.4.attn.qkv.weight
 | -0.000 | -0.009 |  0.007 |  0.002 | torch.Size([540]) || layers.1.residual_group.blocks.4.attn.qkv.bias
 |  0.000 | -0.089 |  0.083 |  0.020 | torch.Size([180, 180]) || layers.1.residual_group.blocks.4.attn.proj.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.4.attn.proj.bias
 |  1.000 |  0.995 |  1.011 |  0.002 | torch.Size([180]) || layers.1.residual_group.blocks.4.norm2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.4.norm2.bias
 | -0.000 | -0.099 |  0.081 |  0.020 | torch.Size([360, 180]) || layers.1.residual_group.blocks.4.mlp.fc1.weight
 | -0.000 | -0.005 |  0.004 |  0.001 | torch.Size([360]) || layers.1.residual_group.blocks.4.mlp.fc1.bias
 | -0.000 | -0.087 |  0.086 |  0.020 | torch.Size([180, 360]) || layers.1.residual_group.blocks.4.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.4.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.1.residual_group.blocks.5.attn_mask
 |  0.999 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.5.norm1.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.5.norm1.bias
 | -0.000 | -0.066 |  0.065 |  0.020 | torch.Size([225, 6]) || layers.1.residual_group.blocks.5.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.1.residual_group.blocks.5.attn.relative_position_index
 |  0.000 | -0.096 |  0.097 |  0.020 | torch.Size([540, 180]) || layers.1.residual_group.blocks.5.attn.qkv.weight
 |  0.000 | -0.010 |  0.011 |  0.003 | torch.Size([540]) || layers.1.residual_group.blocks.5.attn.qkv.bias
 | -0.000 | -0.081 |  0.083 |  0.020 | torch.Size([180, 180]) || layers.1.residual_group.blocks.5.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.5.attn.proj.bias
 |  1.000 |  0.994 |  1.011 |  0.002 | torch.Size([180]) || layers.1.residual_group.blocks.5.norm2.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.5.norm2.bias
 |  0.000 | -0.101 |  0.080 |  0.020 | torch.Size([360, 180]) || layers.1.residual_group.blocks.5.mlp.fc1.weight
 | -0.000 | -0.005 |  0.006 |  0.001 | torch.Size([360]) || layers.1.residual_group.blocks.5.mlp.fc1.bias
 |  0.000 | -0.083 |  0.098 |  0.020 | torch.Size([180, 360]) || layers.1.residual_group.blocks.5.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.1.residual_group.blocks.5.mlp.fc2.bias
 | -0.000 | -0.040 |  0.036 |  0.014 | torch.Size([180, 180, 3, 3]) || layers.1.conv.weight
 |  0.000 | -0.025 |  0.025 |  0.013 | torch.Size([180]) || layers.1.conv.bias
 |  1.000 |  0.997 |  1.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.0.norm1.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.0.norm1.bias
 |  0.000 | -0.061 |  0.067 |  0.020 | torch.Size([225, 6]) || layers.2.residual_group.blocks.0.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.2.residual_group.blocks.0.attn.relative_position_index
 |  0.000 | -0.090 |  0.093 |  0.020 | torch.Size([540, 180]) || layers.2.residual_group.blocks.0.attn.qkv.weight
 | -0.000 | -0.007 |  0.008 |  0.002 | torch.Size([540]) || layers.2.residual_group.blocks.0.attn.qkv.bias
 |  0.000 | -0.080 |  0.077 |  0.020 | torch.Size([180, 180]) || layers.2.residual_group.blocks.0.attn.proj.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.0.attn.proj.bias
 |  1.000 |  0.995 |  1.009 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.0.norm2.weight
 | -0.000 | -0.005 |  0.004 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.0.norm2.bias
 | -0.000 | -0.083 |  0.089 |  0.020 | torch.Size([360, 180]) || layers.2.residual_group.blocks.0.mlp.fc1.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([360]) || layers.2.residual_group.blocks.0.mlp.fc1.bias
 |  0.000 | -0.087 |  0.094 |  0.020 | torch.Size([180, 360]) || layers.2.residual_group.blocks.0.mlp.fc2.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.0.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.2.residual_group.blocks.1.attn_mask
 |  0.999 |  0.995 |  1.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.1.norm1.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.1.norm1.bias
 | -0.000 | -0.065 |  0.067 |  0.020 | torch.Size([225, 6]) || layers.2.residual_group.blocks.1.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.2.residual_group.blocks.1.attn.relative_position_index
 | -0.000 | -0.084 |  0.091 |  0.020 | torch.Size([540, 180]) || layers.2.residual_group.blocks.1.attn.qkv.weight
 | -0.000 | -0.010 |  0.010 |  0.003 | torch.Size([540]) || layers.2.residual_group.blocks.1.attn.qkv.bias
 |  0.000 | -0.086 |  0.084 |  0.020 | torch.Size([180, 180]) || layers.2.residual_group.blocks.1.attn.proj.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.1.attn.proj.bias
 |  1.000 |  0.995 |  1.019 |  0.002 | torch.Size([180]) || layers.2.residual_group.blocks.1.norm2.weight
 | -0.000 | -0.005 |  0.004 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.1.norm2.bias
 |  0.000 | -0.087 |  0.088 |  0.020 | torch.Size([360, 180]) || layers.2.residual_group.blocks.1.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.2.residual_group.blocks.1.mlp.fc1.bias
 | -0.000 | -0.087 |  0.079 |  0.020 | torch.Size([180, 360]) || layers.2.residual_group.blocks.1.mlp.fc2.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.1.mlp.fc2.bias
 |  1.000 |  0.994 |  1.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.2.norm1.weight
 | -0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.2.norm1.bias
 | -0.000 | -0.063 |  0.059 |  0.021 | torch.Size([225, 6]) || layers.2.residual_group.blocks.2.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.2.residual_group.blocks.2.attn.relative_position_index
 | -0.000 | -0.101 |  0.087 |  0.020 | torch.Size([540, 180]) || layers.2.residual_group.blocks.2.attn.qkv.weight
 | -0.000 | -0.008 |  0.008 |  0.002 | torch.Size([540]) || layers.2.residual_group.blocks.2.attn.qkv.bias
 |  0.000 | -0.079 |  0.081 |  0.020 | torch.Size([180, 180]) || layers.2.residual_group.blocks.2.attn.proj.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.2.attn.proj.bias
 |  1.000 |  0.995 |  1.007 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.2.norm2.weight
 | -0.000 | -0.003 |  0.005 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.2.norm2.bias
 | -0.000 | -0.083 |  0.086 |  0.020 | torch.Size([360, 180]) || layers.2.residual_group.blocks.2.mlp.fc1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([360]) || layers.2.residual_group.blocks.2.mlp.fc1.bias
 |  0.000 | -0.082 |  0.076 |  0.020 | torch.Size([180, 360]) || layers.2.residual_group.blocks.2.mlp.fc2.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.2.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.2.residual_group.blocks.3.attn_mask
 |  0.999 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.3.norm1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.3.norm1.bias
 | -0.001 | -0.066 |  0.062 |  0.020 | torch.Size([225, 6]) || layers.2.residual_group.blocks.3.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.2.residual_group.blocks.3.attn.relative_position_index
 |  0.000 | -0.086 |  0.088 |  0.020 | torch.Size([540, 180]) || layers.2.residual_group.blocks.3.attn.qkv.weight
 |  0.000 | -0.011 |  0.011 |  0.003 | torch.Size([540]) || layers.2.residual_group.blocks.3.attn.qkv.bias
 | -0.000 | -0.074 |  0.082 |  0.020 | torch.Size([180, 180]) || layers.2.residual_group.blocks.3.attn.proj.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.3.attn.proj.bias
 |  1.000 |  0.995 |  1.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.3.norm2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.3.norm2.bias
 | -0.000 | -0.078 |  0.086 |  0.020 | torch.Size([360, 180]) || layers.2.residual_group.blocks.3.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.2.residual_group.blocks.3.mlp.fc1.bias
 |  0.000 | -0.085 |  0.083 |  0.020 | torch.Size([180, 360]) || layers.2.residual_group.blocks.3.mlp.fc2.weight
 |  0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.3.mlp.fc2.bias
 |  1.000 |  0.997 |  1.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.4.norm1.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.4.norm1.bias
 | -0.000 | -0.059 |  0.057 |  0.020 | torch.Size([225, 6]) || layers.2.residual_group.blocks.4.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.2.residual_group.blocks.4.attn.relative_position_index
 |  0.000 | -0.091 |  0.086 |  0.020 | torch.Size([540, 180]) || layers.2.residual_group.blocks.4.attn.qkv.weight
 | -0.000 | -0.008 |  0.008 |  0.002 | torch.Size([540]) || layers.2.residual_group.blocks.4.attn.qkv.bias
 | -0.000 | -0.082 |  0.087 |  0.020 | torch.Size([180, 180]) || layers.2.residual_group.blocks.4.attn.proj.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.4.attn.proj.bias
 |  1.000 |  0.995 |  1.006 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.4.norm2.weight
 |  0.000 | -0.005 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.4.norm2.bias
 | -0.000 | -0.081 |  0.085 |  0.020 | torch.Size([360, 180]) || layers.2.residual_group.blocks.4.mlp.fc1.weight
 |  0.000 | -0.002 |  0.004 |  0.001 | torch.Size([360]) || layers.2.residual_group.blocks.4.mlp.fc1.bias
 | -0.000 | -0.091 |  0.095 |  0.020 | torch.Size([180, 360]) || layers.2.residual_group.blocks.4.mlp.fc2.weight
 | -0.000 | -0.002 |  0.001 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.4.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.2.residual_group.blocks.5.attn_mask
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.5.norm1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.5.norm1.bias
 |  0.000 | -0.087 |  0.064 |  0.020 | torch.Size([225, 6]) || layers.2.residual_group.blocks.5.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.2.residual_group.blocks.5.attn.relative_position_index
 | -0.000 | -0.106 |  0.085 |  0.020 | torch.Size([540, 180]) || layers.2.residual_group.blocks.5.attn.qkv.weight
 |  0.000 | -0.009 |  0.010 |  0.002 | torch.Size([540]) || layers.2.residual_group.blocks.5.attn.qkv.bias
 |  0.000 | -0.097 |  0.088 |  0.020 | torch.Size([180, 180]) || layers.2.residual_group.blocks.5.attn.proj.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.5.attn.proj.bias
 |  1.000 |  0.994 |  1.005 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.5.norm2.weight
 |  0.000 | -0.004 |  0.005 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.5.norm2.bias
 | -0.000 | -0.089 |  0.088 |  0.020 | torch.Size([360, 180]) || layers.2.residual_group.blocks.5.mlp.fc1.weight
 | -0.000 | -0.006 |  0.003 |  0.001 | torch.Size([360]) || layers.2.residual_group.blocks.5.mlp.fc1.bias
 | -0.000 | -0.081 |  0.080 |  0.020 | torch.Size([180, 360]) || layers.2.residual_group.blocks.5.mlp.fc2.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.2.residual_group.blocks.5.mlp.fc2.bias
 | -0.000 | -0.043 |  0.043 |  0.014 | torch.Size([180, 180, 3, 3]) || layers.2.conv.weight
 | -0.000 | -0.024 |  0.026 |  0.015 | torch.Size([180]) || layers.2.conv.bias
 |  1.000 |  0.997 |  1.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.0.norm1.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.0.norm1.bias
 |  0.000 | -0.066 |  0.062 |  0.020 | torch.Size([225, 6]) || layers.3.residual_group.blocks.0.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.3.residual_group.blocks.0.attn.relative_position_index
 | -0.000 | -0.092 |  0.092 |  0.020 | torch.Size([540, 180]) || layers.3.residual_group.blocks.0.attn.qkv.weight
 |  0.000 | -0.004 |  0.006 |  0.001 | torch.Size([540]) || layers.3.residual_group.blocks.0.attn.qkv.bias
 |  0.000 | -0.086 |  0.090 |  0.020 | torch.Size([180, 180]) || layers.3.residual_group.blocks.0.attn.proj.weight
 |  0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.0.attn.proj.bias
 |  1.000 |  0.995 |  1.007 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.0.norm2.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.0.norm2.bias
 |  0.000 | -0.086 |  0.082 |  0.020 | torch.Size([360, 180]) || layers.3.residual_group.blocks.0.mlp.fc1.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([360]) || layers.3.residual_group.blocks.0.mlp.fc1.bias
 | -0.000 | -0.088 |  0.085 |  0.020 | torch.Size([180, 360]) || layers.3.residual_group.blocks.0.mlp.fc2.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.0.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.3.residual_group.blocks.1.attn_mask
 |  1.000 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.1.norm1.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.1.norm1.bias
 | -0.001 | -0.060 |  0.066 |  0.021 | torch.Size([225, 6]) || layers.3.residual_group.blocks.1.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.3.residual_group.blocks.1.attn.relative_position_index
 |  0.000 | -0.088 |  0.089 |  0.020 | torch.Size([540, 180]) || layers.3.residual_group.blocks.1.attn.qkv.weight
 | -0.000 | -0.009 |  0.008 |  0.002 | torch.Size([540]) || layers.3.residual_group.blocks.1.attn.qkv.bias
 | -0.000 | -0.081 |  0.082 |  0.020 | torch.Size([180, 180]) || layers.3.residual_group.blocks.1.attn.proj.weight
 |  0.000 | -0.005 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.1.attn.proj.bias
 |  1.000 |  0.993 |  1.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.1.norm2.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.1.norm2.bias
 | -0.000 | -0.095 |  0.085 |  0.020 | torch.Size([360, 180]) || layers.3.residual_group.blocks.1.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.3.residual_group.blocks.1.mlp.fc1.bias
 | -0.000 | -0.082 |  0.094 |  0.020 | torch.Size([180, 360]) || layers.3.residual_group.blocks.1.mlp.fc2.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.1.mlp.fc2.bias
 |  1.000 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.2.norm1.weight
 |  0.000 | -0.002 |  0.004 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.2.norm1.bias
 | -0.001 | -0.072 |  0.068 |  0.020 | torch.Size([225, 6]) || layers.3.residual_group.blocks.2.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.3.residual_group.blocks.2.attn.relative_position_index
 | -0.000 | -0.096 |  0.082 |  0.020 | torch.Size([540, 180]) || layers.3.residual_group.blocks.2.attn.qkv.weight
 | -0.000 | -0.007 |  0.009 |  0.002 | torch.Size([540]) || layers.3.residual_group.blocks.2.attn.qkv.bias
 | -0.000 | -0.078 |  0.081 |  0.020 | torch.Size([180, 180]) || layers.3.residual_group.blocks.2.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.2.attn.proj.bias
 |  1.000 |  0.997 |  1.005 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.2.norm2.weight
 |  0.000 | -0.002 |  0.004 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.2.norm2.bias
 | -0.000 | -0.095 |  0.085 |  0.020 | torch.Size([360, 180]) || layers.3.residual_group.blocks.2.mlp.fc1.weight
 | -0.000 | -0.004 |  0.004 |  0.001 | torch.Size([360]) || layers.3.residual_group.blocks.2.mlp.fc1.bias
 | -0.000 | -0.090 |  0.087 |  0.020 | torch.Size([180, 360]) || layers.3.residual_group.blocks.2.mlp.fc2.weight
 |  0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.2.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.3.residual_group.blocks.3.attn_mask
 |  1.000 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.3.norm1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.3.norm1.bias
 |  0.001 | -0.064 |  0.063 |  0.020 | torch.Size([225, 6]) || layers.3.residual_group.blocks.3.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.3.residual_group.blocks.3.attn.relative_position_index
 | -0.000 | -0.088 |  0.097 |  0.020 | torch.Size([540, 180]) || layers.3.residual_group.blocks.3.attn.qkv.weight
 | -0.000 | -0.008 |  0.007 |  0.002 | torch.Size([540]) || layers.3.residual_group.blocks.3.attn.qkv.bias
 | -0.000 | -0.083 |  0.077 |  0.020 | torch.Size([180, 180]) || layers.3.residual_group.blocks.3.attn.proj.weight
 |  0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.3.attn.proj.bias
 |  1.000 |  0.995 |  1.004 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.3.norm2.weight
 | -0.000 | -0.005 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.3.norm2.bias
 |  0.000 | -0.085 |  0.085 |  0.020 | torch.Size([360, 180]) || layers.3.residual_group.blocks.3.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.3.residual_group.blocks.3.mlp.fc1.bias
 |  0.000 | -0.081 |  0.076 |  0.020 | torch.Size([180, 360]) || layers.3.residual_group.blocks.3.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.3.mlp.fc2.bias
 |  1.000 |  0.997 |  1.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.4.norm1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.4.norm1.bias
 |  0.001 | -0.062 |  0.069 |  0.020 | torch.Size([225, 6]) || layers.3.residual_group.blocks.4.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.3.residual_group.blocks.4.attn.relative_position_index
 |  0.000 | -0.083 |  0.079 |  0.020 | torch.Size([540, 180]) || layers.3.residual_group.blocks.4.attn.qkv.weight
 |  0.000 | -0.007 |  0.006 |  0.002 | torch.Size([540]) || layers.3.residual_group.blocks.4.attn.qkv.bias
 | -0.000 | -0.103 |  0.085 |  0.020 | torch.Size([180, 180]) || layers.3.residual_group.blocks.4.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.4.attn.proj.bias
 |  1.000 |  0.994 |  1.005 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.4.norm2.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.4.norm2.bias
 | -0.000 | -0.099 |  0.081 |  0.020 | torch.Size([360, 180]) || layers.3.residual_group.blocks.4.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.3.residual_group.blocks.4.mlp.fc1.bias
 | -0.000 | -0.085 |  0.083 |  0.020 | torch.Size([180, 360]) || layers.3.residual_group.blocks.4.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.4.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.3.residual_group.blocks.5.attn_mask
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.5.norm1.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.5.norm1.bias
 | -0.000 | -0.072 |  0.062 |  0.020 | torch.Size([225, 6]) || layers.3.residual_group.blocks.5.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.3.residual_group.blocks.5.attn.relative_position_index
 |  0.000 | -0.089 |  0.086 |  0.020 | torch.Size([540, 180]) || layers.3.residual_group.blocks.5.attn.qkv.weight
 |  0.000 | -0.009 |  0.010 |  0.003 | torch.Size([540]) || layers.3.residual_group.blocks.5.attn.qkv.bias
 | -0.000 | -0.083 |  0.089 |  0.020 | torch.Size([180, 180]) || layers.3.residual_group.blocks.5.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.5.attn.proj.bias
 |  1.000 |  0.996 |  1.004 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.5.norm2.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.5.norm2.bias
 |  0.000 | -0.082 |  0.080 |  0.020 | torch.Size([360, 180]) || layers.3.residual_group.blocks.5.mlp.fc1.weight
 | -0.000 | -0.002 |  0.002 |  0.001 | torch.Size([360]) || layers.3.residual_group.blocks.5.mlp.fc1.bias
 |  0.000 | -0.085 |  0.096 |  0.020 | torch.Size([180, 360]) || layers.3.residual_group.blocks.5.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.3.residual_group.blocks.5.mlp.fc2.bias
 | -0.000 | -0.039 |  0.042 |  0.014 | torch.Size([180, 180, 3, 3]) || layers.3.conv.weight
 | -0.001 | -0.025 |  0.025 |  0.014 | torch.Size([180]) || layers.3.conv.bias
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.0.norm1.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.0.norm1.bias
 | -0.001 | -0.077 |  0.055 |  0.020 | torch.Size([225, 6]) || layers.4.residual_group.blocks.0.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.4.residual_group.blocks.0.attn.relative_position_index
 |  0.000 | -0.096 |  0.094 |  0.020 | torch.Size([540, 180]) || layers.4.residual_group.blocks.0.attn.qkv.weight
 | -0.000 | -0.004 |  0.004 |  0.001 | torch.Size([540]) || layers.4.residual_group.blocks.0.attn.qkv.bias
 | -0.000 | -0.095 |  0.074 |  0.020 | torch.Size([180, 180]) || layers.4.residual_group.blocks.0.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.0.attn.proj.bias
 |  1.000 |  0.996 |  1.005 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.0.norm2.weight
 |  0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.0.norm2.bias
 | -0.000 | -0.083 |  0.093 |  0.020 | torch.Size([360, 180]) || layers.4.residual_group.blocks.0.mlp.fc1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([360]) || layers.4.residual_group.blocks.0.mlp.fc1.bias
 |  0.000 | -0.095 |  0.079 |  0.020 | torch.Size([180, 360]) || layers.4.residual_group.blocks.0.mlp.fc2.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.0.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.4.residual_group.blocks.1.attn_mask
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.1.norm1.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.1.norm1.bias
 | -0.001 | -0.066 |  0.070 |  0.020 | torch.Size([225, 6]) || layers.4.residual_group.blocks.1.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.4.residual_group.blocks.1.attn.relative_position_index
 | -0.000 | -0.105 |  0.100 |  0.020 | torch.Size([540, 180]) || layers.4.residual_group.blocks.1.attn.qkv.weight
 | -0.000 | -0.005 |  0.006 |  0.001 | torch.Size([540]) || layers.4.residual_group.blocks.1.attn.qkv.bias
 |  0.000 | -0.077 |  0.090 |  0.020 | torch.Size([180, 180]) || layers.4.residual_group.blocks.1.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.1.attn.proj.bias
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.1.norm2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.1.norm2.bias
 | -0.000 | -0.093 |  0.098 |  0.020 | torch.Size([360, 180]) || layers.4.residual_group.blocks.1.mlp.fc1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([360]) || layers.4.residual_group.blocks.1.mlp.fc1.bias
 | -0.000 | -0.085 |  0.085 |  0.020 | torch.Size([180, 360]) || layers.4.residual_group.blocks.1.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.1.mlp.fc2.bias
 |  0.999 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.2.norm1.weight
 |  0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.2.norm1.bias
 |  0.000 | -0.068 |  0.055 |  0.020 | torch.Size([225, 6]) || layers.4.residual_group.blocks.2.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.4.residual_group.blocks.2.attn.relative_position_index
 | -0.000 | -0.088 |  0.098 |  0.020 | torch.Size([540, 180]) || layers.4.residual_group.blocks.2.attn.qkv.weight
 | -0.000 | -0.005 |  0.003 |  0.001 | torch.Size([540]) || layers.4.residual_group.blocks.2.attn.qkv.bias
 |  0.000 | -0.085 |  0.086 |  0.020 | torch.Size([180, 180]) || layers.4.residual_group.blocks.2.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.2.attn.proj.bias
 |  1.000 |  0.995 |  1.007 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.2.norm2.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.2.norm2.bias
 |  0.000 | -0.085 |  0.085 |  0.020 | torch.Size([360, 180]) || layers.4.residual_group.blocks.2.mlp.fc1.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([360]) || layers.4.residual_group.blocks.2.mlp.fc1.bias
 |  0.000 | -0.085 |  0.087 |  0.020 | torch.Size([180, 360]) || layers.4.residual_group.blocks.2.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.2.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.4.residual_group.blocks.3.attn_mask
 |  1.000 |  0.996 |  1.004 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.3.norm1.weight
 |  0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.3.norm1.bias
 | -0.000 | -0.070 |  0.063 |  0.020 | torch.Size([225, 6]) || layers.4.residual_group.blocks.3.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.4.residual_group.blocks.3.attn.relative_position_index
 | -0.000 | -0.086 |  0.085 |  0.020 | torch.Size([540, 180]) || layers.4.residual_group.blocks.3.attn.qkv.weight
 | -0.000 | -0.007 |  0.006 |  0.002 | torch.Size([540]) || layers.4.residual_group.blocks.3.attn.qkv.bias
 | -0.000 | -0.075 |  0.087 |  0.020 | torch.Size([180, 180]) || layers.4.residual_group.blocks.3.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.3.attn.proj.bias
 |  1.000 |  0.996 |  1.007 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.3.norm2.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.3.norm2.bias
 | -0.000 | -0.082 |  0.097 |  0.020 | torch.Size([360, 180]) || layers.4.residual_group.blocks.3.mlp.fc1.weight
 | -0.000 | -0.003 |  0.004 |  0.001 | torch.Size([360]) || layers.4.residual_group.blocks.3.mlp.fc1.bias
 |  0.000 | -0.085 |  0.080 |  0.020 | torch.Size([180, 360]) || layers.4.residual_group.blocks.3.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.3.mlp.fc2.bias
 |  1.000 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.4.norm1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.4.norm1.bias
 |  0.001 | -0.074 |  0.065 |  0.020 | torch.Size([225, 6]) || layers.4.residual_group.blocks.4.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.4.residual_group.blocks.4.attn.relative_position_index
 | -0.000 | -0.083 |  0.079 |  0.020 | torch.Size([540, 180]) || layers.4.residual_group.blocks.4.attn.qkv.weight
 | -0.000 | -0.005 |  0.005 |  0.001 | torch.Size([540]) || layers.4.residual_group.blocks.4.attn.qkv.bias
 |  0.000 | -0.084 |  0.076 |  0.020 | torch.Size([180, 180]) || layers.4.residual_group.blocks.4.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.4.attn.proj.bias
 |  1.000 |  0.996 |  1.007 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.4.norm2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.4.norm2.bias
 |  0.000 | -0.090 |  0.083 |  0.020 | torch.Size([360, 180]) || layers.4.residual_group.blocks.4.mlp.fc1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([360]) || layers.4.residual_group.blocks.4.mlp.fc1.bias
 |  0.000 | -0.082 |  0.080 |  0.020 | torch.Size([180, 360]) || layers.4.residual_group.blocks.4.mlp.fc2.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.4.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.4.residual_group.blocks.5.attn_mask
 |  1.000 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.5.norm1.weight
 |  0.000 | -0.002 |  0.005 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.5.norm1.bias
 | -0.000 | -0.077 |  0.068 |  0.020 | torch.Size([225, 6]) || layers.4.residual_group.blocks.5.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.4.residual_group.blocks.5.attn.relative_position_index
 | -0.000 | -0.088 |  0.089 |  0.020 | torch.Size([540, 180]) || layers.4.residual_group.blocks.5.attn.qkv.weight
 | -0.000 | -0.005 |  0.006 |  0.002 | torch.Size([540]) || layers.4.residual_group.blocks.5.attn.qkv.bias
 | -0.000 | -0.077 |  0.081 |  0.020 | torch.Size([180, 180]) || layers.4.residual_group.blocks.5.attn.proj.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.5.attn.proj.bias
 |  1.000 |  0.996 |  1.006 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.5.norm2.weight
 |  0.000 | -0.002 |  0.002 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.5.norm2.bias
 |  0.000 | -0.086 |  0.093 |  0.020 | torch.Size([360, 180]) || layers.4.residual_group.blocks.5.mlp.fc1.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([360]) || layers.4.residual_group.blocks.5.mlp.fc1.bias
 |  0.000 | -0.086 |  0.083 |  0.020 | torch.Size([180, 360]) || layers.4.residual_group.blocks.5.mlp.fc2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.4.residual_group.blocks.5.mlp.fc2.bias
 |  0.000 | -0.039 |  0.037 |  0.014 | torch.Size([180, 180, 3, 3]) || layers.4.conv.weight
 |  0.001 | -0.024 |  0.025 |  0.015 | torch.Size([180]) || layers.4.conv.bias
 |  1.000 |  0.995 |  1.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.0.norm1.weight
 | -0.000 | -0.002 |  0.005 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.0.norm1.bias
 | -0.001 | -0.070 |  0.072 |  0.020 | torch.Size([225, 6]) || layers.5.residual_group.blocks.0.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.5.residual_group.blocks.0.attn.relative_position_index
 | -0.000 | -0.087 |  0.080 |  0.020 | torch.Size([540, 180]) || layers.5.residual_group.blocks.0.attn.qkv.weight
 |  0.000 | -0.005 |  0.006 |  0.001 | torch.Size([540]) || layers.5.residual_group.blocks.0.attn.qkv.bias
 | -0.000 | -0.081 |  0.088 |  0.020 | torch.Size([180, 180]) || layers.5.residual_group.blocks.0.attn.proj.weight
 | -0.000 | -0.005 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.0.attn.proj.bias
 |  1.000 |  0.995 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.0.norm2.weight
 | -0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.0.norm2.bias
 |  0.000 | -0.082 |  0.083 |  0.020 | torch.Size([360, 180]) || layers.5.residual_group.blocks.0.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.5.residual_group.blocks.0.mlp.fc1.bias
 | -0.000 | -0.089 |  0.084 |  0.020 | torch.Size([180, 360]) || layers.5.residual_group.blocks.0.mlp.fc2.weight
 |  0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.0.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.5.residual_group.blocks.1.attn_mask
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.1.norm1.weight
 |  0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.1.norm1.bias
 |  0.000 | -0.063 |  0.056 |  0.020 | torch.Size([225, 6]) || layers.5.residual_group.blocks.1.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.5.residual_group.blocks.1.attn.relative_position_index
 |  0.000 | -0.102 |  0.088 |  0.020 | torch.Size([540, 180]) || layers.5.residual_group.blocks.1.attn.qkv.weight
 |  0.000 | -0.005 |  0.007 |  0.001 | torch.Size([540]) || layers.5.residual_group.blocks.1.attn.qkv.bias
 |  0.000 | -0.081 |  0.090 |  0.020 | torch.Size([180, 180]) || layers.5.residual_group.blocks.1.attn.proj.weight
 | -0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.1.attn.proj.bias
 |  0.999 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.1.norm2.weight
 |  0.000 | -0.003 |  0.004 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.1.norm2.bias
 | -0.000 | -0.086 |  0.089 |  0.020 | torch.Size([360, 180]) || layers.5.residual_group.blocks.1.mlp.fc1.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([360]) || layers.5.residual_group.blocks.1.mlp.fc1.bias
 | -0.000 | -0.087 |  0.085 |  0.020 | torch.Size([180, 360]) || layers.5.residual_group.blocks.1.mlp.fc2.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.1.mlp.fc2.bias
 |  1.000 |  0.997 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.2.norm1.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.2.norm1.bias
 | -0.001 | -0.072 |  0.067 |  0.020 | torch.Size([225, 6]) || layers.5.residual_group.blocks.2.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.5.residual_group.blocks.2.attn.relative_position_index
 |  0.000 | -0.088 |  0.100 |  0.020 | torch.Size([540, 180]) || layers.5.residual_group.blocks.2.attn.qkv.weight
 | -0.000 | -0.004 |  0.004 |  0.001 | torch.Size([540]) || layers.5.residual_group.blocks.2.attn.qkv.bias
 | -0.000 | -0.084 |  0.098 |  0.020 | torch.Size([180, 180]) || layers.5.residual_group.blocks.2.attn.proj.weight
 |  0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.2.attn.proj.bias
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.2.norm2.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.2.norm2.bias
 |  0.000 | -0.087 |  0.092 |  0.020 | torch.Size([360, 180]) || layers.5.residual_group.blocks.2.mlp.fc1.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([360]) || layers.5.residual_group.blocks.2.mlp.fc1.bias
 | -0.000 | -0.081 |  0.080 |  0.020 | torch.Size([180, 360]) || layers.5.residual_group.blocks.2.mlp.fc2.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.2.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.5.residual_group.blocks.3.attn_mask
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.3.norm1.weight
 | -0.000 | -0.003 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.3.norm1.bias
 |  0.000 | -0.069 |  0.077 |  0.020 | torch.Size([225, 6]) || layers.5.residual_group.blocks.3.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.5.residual_group.blocks.3.attn.relative_position_index
 |  0.000 | -0.085 |  0.078 |  0.020 | torch.Size([540, 180]) || layers.5.residual_group.blocks.3.attn.qkv.weight
 |  0.000 | -0.005 |  0.004 |  0.001 | torch.Size([540]) || layers.5.residual_group.blocks.3.attn.qkv.bias
 |  0.000 | -0.072 |  0.082 |  0.020 | torch.Size([180, 180]) || layers.5.residual_group.blocks.3.attn.proj.weight
 | -0.000 | -0.005 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.3.attn.proj.bias
 |  1.000 |  0.995 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.3.norm2.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.3.norm2.bias
 | -0.000 | -0.088 |  0.086 |  0.020 | torch.Size([360, 180]) || layers.5.residual_group.blocks.3.mlp.fc1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([360]) || layers.5.residual_group.blocks.3.mlp.fc1.bias
 |  0.000 | -0.076 |  0.081 |  0.020 | torch.Size([180, 360]) || layers.5.residual_group.blocks.3.mlp.fc2.weight
 | -0.000 | -0.005 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.3.mlp.fc2.bias
 |  1.000 |  0.996 |  1.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.4.norm1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.4.norm1.bias
 | -0.000 | -0.059 |  0.070 |  0.020 | torch.Size([225, 6]) || layers.5.residual_group.blocks.4.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.5.residual_group.blocks.4.attn.relative_position_index
 |  0.000 | -0.094 |  0.093 |  0.020 | torch.Size([540, 180]) || layers.5.residual_group.blocks.4.attn.qkv.weight
 |  0.000 | -0.005 |  0.005 |  0.001 | torch.Size([540]) || layers.5.residual_group.blocks.4.attn.qkv.bias
 |  0.000 | -0.073 |  0.080 |  0.020 | torch.Size([180, 180]) || layers.5.residual_group.blocks.4.attn.proj.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.4.attn.proj.bias
 |  1.000 |  0.996 |  1.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.4.norm2.weight
 |  0.000 | -0.003 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.4.norm2.bias
 |  0.000 | -0.083 |  0.087 |  0.020 | torch.Size([360, 180]) || layers.5.residual_group.blocks.4.mlp.fc1.weight
 | -0.000 | -0.003 |  0.003 |  0.001 | torch.Size([360]) || layers.5.residual_group.blocks.4.mlp.fc1.bias
 | -0.000 | -0.097 |  0.085 |  0.020 | torch.Size([180, 360]) || layers.5.residual_group.blocks.4.mlp.fc2.weight
 | -0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.4.mlp.fc2.bias
 | -12.109 | -100.000 |  0.000 | 32.624 | torch.Size([64, 64, 64]) || layers.5.residual_group.blocks.5.attn_mask
 |  1.000 |  0.995 |  1.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.5.norm1.weight
 |  0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.5.norm1.bias
 |  0.001 | -0.058 |  0.065 |  0.020 | torch.Size([225, 6]) || layers.5.residual_group.blocks.5.attn.relative_position_bias_table
 | 112.000 |  0.000 | 224.000 | 48.719 | torch.Size([64, 64]) || layers.5.residual_group.blocks.5.attn.relative_position_index
 | -0.000 | -0.088 |  0.092 |  0.020 | torch.Size([540, 180]) || layers.5.residual_group.blocks.5.attn.qkv.weight
 | -0.000 | -0.004 |  0.005 |  0.001 | torch.Size([540]) || layers.5.residual_group.blocks.5.attn.qkv.bias
 | -0.000 | -0.087 |  0.083 |  0.020 | torch.Size([180, 180]) || layers.5.residual_group.blocks.5.attn.proj.weight
 | -0.000 | -0.004 |  0.003 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.5.attn.proj.bias
 |  1.000 |  0.996 |  1.004 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.5.norm2.weight
 |  0.000 | -0.004 |  0.004 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.5.norm2.bias
 |  0.000 | -0.086 |  0.083 |  0.020 | torch.Size([360, 180]) || layers.5.residual_group.blocks.5.mlp.fc1.weight
 | -0.000 | -0.002 |  0.003 |  0.001 | torch.Size([360]) || layers.5.residual_group.blocks.5.mlp.fc1.bias
 | -0.000 | -0.091 |  0.085 |  0.020 | torch.Size([180, 360]) || layers.5.residual_group.blocks.5.mlp.fc2.weight
 | -0.000 | -0.004 |  0.002 |  0.001 | torch.Size([180]) || layers.5.residual_group.blocks.5.mlp.fc2.bias
 | -0.000 | -0.033 |  0.033 |  0.014 | torch.Size([180, 180, 3, 3]) || layers.5.conv.weight
 | -0.002 | -0.025 |  0.026 |  0.015 | torch.Size([180]) || layers.5.conv.bias
 |  0.999 |  0.993 |  1.011 |  0.002 | torch.Size([180]) || norm.weight
 |  0.000 | -0.005 |  0.005 |  0.001 | torch.Size([180]) || norm.bias
 |  0.000 | -0.037 |  0.033 |  0.014 | torch.Size([180, 180, 3, 3]) || conv_after_body.weight
 |  0.001 | -0.024 |  0.024 |  0.015 | torch.Size([180]) || conv_after_body.bias
 | -0.000 | -0.044 |  0.045 |  0.014 | torch.Size([64, 180, 3, 3]) || conv_before_upsample.0.weight
 | -0.000 | -0.024 |  0.025 |  0.015 | torch.Size([64]) || conv_before_upsample.0.bias
 | -0.000 | -0.079 |  0.079 |  0.024 | torch.Size([256, 64, 3, 3]) || upsample.0.weight
 |  0.000 | -0.042 |  0.043 |  0.024 | torch.Size([256]) || upsample.0.bias
 |  0.000 | -0.047 |  0.048 |  0.024 | torch.Size([256, 64, 3, 3]) || upsample.2.weight
 |  0.002 | -0.042 |  0.044 |  0.024 | torch.Size([256]) || upsample.2.bias
 | -0.001 | -0.043 |  0.042 |  0.024 | torch.Size([3, 64, 3, 3]) || conv_last.weight
 |  0.018 |  0.002 |  0.030 |  0.015 | torch.Size([3]) || conv_last.bias

/usr/local/lib/python3.11/dist-packages/torch/optim/lr_scheduler.py:227: UserWarning: Detected call of `lr_scheduler.step()` before `optimizer.step()`. In PyTorch 1.1.0 and later, you should call them in the opposite order: `optimizer.step()` before `lr_scheduler.step()`.  Failure to do this will result in PyTorch skipping the first value of the learning rate schedule. See more details at https://pytorch.org/docs/stable/optim.html#how-to-adjust-learning-rate
  warnings.warn(
/usr/local/lib/python3.11/dist-packages/torch/optim/lr_scheduler.py:243: UserWarning: The epoch parameter in `scheduler.step()` was not necessary and is being deprecated where possible. Please use `scheduler.step()` to step the scheduler. During the deprecation, if epoch is different from None, the closed form is used instead of the new chainable form, where available. Please open an issue if you are unable to replicate your use case: https://github.com/pytorch/pytorch/issues/new/choose.
  warnings.warn(EPOCH_DEPRECATION_WARNING, UserWarning)
/usr/local/lib/python3.11/dist-packages/torch/optim/lr_scheduler.py:227: UserWarning: Detected call of `lr_scheduler.step()` before `optimizer.step()`. In PyTorch 1.1.0 and later, you should call them in the opposite order: `optimizer.step()` before `lr_scheduler.step()`.  Failure to do this will result in PyTorch skipping the first value of the learning rate schedule. See more details at https://pytorch.org/docs/stable/optim.html#how-to-adjust-learning-rate
  warnings.warn(
/usr/local/lib/python3.11/dist-packages/torch/optim/lr_scheduler.py:243: UserWarning: The epoch parameter in `scheduler.step()` was not necessary and is being deprecated where possible. Please use `scheduler.step()` to step the scheduler. During the deprecation, if epoch is different from None, the closed form is used instead of the new chainable form, where available. Please open an issue if you are unable to replicate your use case: https://github.com/pytorch/pytorch/issues/new/choose.
  warnings.warn(EPOCH_DEPRECATION_WARNING, UserWarning)
/usr/local/lib/python3.11/dist-packages/torch/optim/lr_scheduler.py:597: UserWarning: To get the last learning rate computed by the scheduler, please use `get_last_lr()`.
  _warn_get_lr_called_within_step(self)
25-12-12 11:46:38.488 : <epoch:  0, iter:     550, lr:1.000e-04> G_loss: 1.508e-02 
25-12-12 11:46:56.869 : <epoch:  0, iter:     600, lr:1.000e-04> G_loss: 3.773e-02 
25-12-12 11:47:15.603 : <epoch:  0, iter:     650, lr:1.000e-04> G_loss: 7.577e-03 
25-12-12 11:47:35.067 : <epoch:  0, iter:     700, lr:1.000e-04> G_loss: 8.405e-03 
25-12-12 11:47:54.834 : <epoch:  0, iter:     750, lr:1.000e-04> G_loss: 1.150e-02 
25-12-12 11:48:15.494 : <epoch:  0, iter:     800, lr:1.000e-04> G_loss: 2.603e-02 
25-12-12 11:48:36.930 : <epoch:  0, iter:     850, lr:1.000e-04> G_loss: 1.741e-02 
25-12-12 11:48:57.675 : <epoch:  0, iter:     900, lr:1.000e-04> G_loss: 1.184e-02 
25-12-12 11:49:18.168 : <epoch:  0, iter:     950, lr:1.000e-04> G_loss: 9.754e-03 
25-12-12 11:49:38.953 : <epoch:  0, iter:   1,000, lr:1.000e-04> G_loss: 8.723e-03 
25-12-12 11:49:38.953 : Saving the model.
25-12-12 11:49:43.263 : ---1--> 00000033_000.png | 34.80dB
25-12-12 11:49:44.925 : ---2--> 00000042_006.png | 31.28dB
25-12-12 11:49:46.510 : ---3--> 00000054_004.png | 39.58dB
25-12-12 11:49:48.131 : ---4--> 00000061_007.png | 31.40dB
25-12-12 11:49:49.771 : ---5--> 00000103_005.png | 35.36dB
25-12-12 11:49:51.351 : ---6--> 00000116_021.png | 35.56dB
25-12-12 11:49:52.936 : ---7--> 00000165_006.png | 38.09dB
25-12-12 11:49:54.510 : ---8--> 00000179_006.png | 37.18dB
25-12-12 11:49:56.086 : ---9--> 00000181_050.png | 32.72dB
25-12-12 11:49:57.679 : --10--> 00000211_024.png | 33.65dB
25-12-12 11:49:59.280 : --11--> 00000211_037.png | 35.85dB
25-12-12 11:50:00.856 : --12--> 00000246_017.png | 37.71dB
25-12-12 11:50:02.457 : --13--> 00000248_009.png | 32.76dB
25-12-12 11:50:04.039 : --14--> 00000248_022.png | 34.03dB
25-12-12 11:50:05.672 : --15--> 00000248_026.png | 37.02dB
25-12-12 11:50:07.304 : --16--> 00000255_001.png | 30.70dB
25-12-12 11:50:08.918 : --17--> 00000279_000.png | 34.84dB
25-12-12 11:50:10.513 : --18--> 00000289_007.png | 35.38dB
25-12-12 11:50:12.128 : --19--> 00000331_000.png | 39.29dB
25-12-12 11:50:13.766 : --20--> 00000339_000.png | 34.28dB
25-12-12 11:50:15.366 : --21--> 00000360_005.png | 36.58dB
25-12-12 11:50:16.965 : --22--> 00000381_004.png | 35.39dB
25-12-12 11:50:18.563 : --23--> 00000398_005.png | 35.86dB
25-12-12 11:50:20.194 : --24--> 00000398_007.png | 30.33dB
25-12-12 11:50:21.803 : --25--> 00000402_006.png | 31.94dB
25-12-12 11:50:23.419 : --26--> 00000417_002.png | 35.09dB
25-12-12 11:50:25.022 : --27--> 00000437_000.png | 35.42dB
25-12-12 11:50:26.620 : --28--> 00000440_000.png | 35.38dB
25-12-12 11:50:28.240 : --29--> 00000443_004.png | 31.73dB
25-12-12 11:50:29.868 : --30--> 00000446_000.png | 35.99dB
25-12-12 11:50:31.517 : --31--> 00000459_045.png | 29.81dB
25-12-12 11:50:33.117 : --32--> 00000468_006.png | 32.13dB
25-12-12 11:50:34.714 : --33--> 00000468_037.png | 34.16dB
25-12-12 11:50:36.333 : --34--> 00000468_047.png | 34.05dB
25-12-12 11:50:37.933 : --35--> 00000481_000.png | 38.41dB
25-12-12 11:50:39.530 : --36--> 00000491_009.png | 35.13dB
25-12-12 11:50:41.152 : --37--> 00000491_011.png | 34.80dB
25-12-12 11:50:42.754 : --38--> 00000491_014.png | 33.55dB
25-12-12 11:50:44.376 : --39--> 00000494_007.png | 33.52dB
25-12-12 11:50:45.979 : --40--> 00000500_006.png | 35.39dB
25-12-12 11:50:47.556 : --41--> 00000506_022.png | 33.20dB
25-12-12 11:50:49.161 : --42--> 00000521_000.png | 37.27dB
25-12-12 11:50:50.738 : --43--> 00000526_001.png | 33.82dB
25-12-12 11:50:52.322 : --44--> 00000533_003.png | 34.49dB
25-12-12 11:50:53.920 : --45--> 00000547_007.png | 35.36dB
25-12-12 11:50:55.520 : --46--> 00000556_003.png | 35.31dB
25-12-12 11:50:57.126 : --47--> 00000573_004.png | 31.11dB
25-12-12 11:50:58.723 : --48--> 00000591_008.png | 35.88dB
25-12-12 11:51:00.364 : --49--> 00000613_004.png | 31.15dB
25-12-12 11:51:01.967 : --50--> 00000623_001.png | 34.08dB
25-12-12 11:51:03.566 : --51--> 00000638_000.png | 35.12dB
25-12-12 11:51:05.202 : --52--> 00000659_001.png | 40.41dB
25-12-12 11:51:06.798 : --53--> 00000704_000.png | 37.41dB
25-12-12 11:51:08.400 : --54--> 00000720_000.png | 35.91dB
25-12-12 11:51:10.001 : --55--> 00000731_008.png | 34.90dB
25-12-12 11:51:11.604 : --56--> 00000743_002.png | 31.04dB
25-12-12 11:51:13.184 : --57--> 00000756_004.png | 36.41dB
25-12-12 11:51:14.799 : --58--> 00000766_010.png | 31.58dB
25-12-12 11:51:16.378 : --59--> 00000776_000.png | 34.03dB
25-12-12 11:51:17.989 : --60--> 00000777_000.png | 36.30dB
25-12-12 11:51:19.578 : --61--> 00000791_000.png | 38.96dB
25-12-12 11:51:21.196 : --62--> 00000798_027.png | 30.93dB
25-12-12 11:51:22.821 : --63--> 00000809_004.png | 35.05dB
25-12-12 11:51:24.484 : --64--> 00000827_003.png | 31.18dB
25-12-12 11:51:26.082 : --65--> 00000827_009.png | 32.68dB
25-12-12 11:51:27.711 : --66--> 00000830_002.png | 32.34dB
25-12-12 11:51:29.293 : --67--> 00000830_005.png | 39.76dB
25-12-12 11:51:30.870 : --68--> 00000853_001.png | 36.98dB
25-12-12 11:51:32.487 : --69--> 00000938_006.png | 31.55dB
25-12-12 11:51:34.063 : --70--> 00000949_000.png | 39.25dB
25-12-12 11:51:35.641 : --71--> 00001029_012.png | 35.01dB
25-12-12 11:51:37.243 : --72--> 00001031_003.png | 35.38dB
25-12-12 11:51:38.842 : --73--> 00001043_005.png | 35.95dB
25-12-12 11:51:40.443 : --74--> 00001075_013.png | 31.02dB
25-12-12 11:51:42.018 : --75--> 00001075_042.png | 36.15dB
25-12-12 11:51:43.637 : --76--> 00001086_000.png | 37.16dB
25-12-12 11:51:45.264 : --77--> 00001088_000.png | 35.41dB
25-12-12 11:51:46.885 : --78--> 00001093_012.png | 33.71dB
25-12-12 11:51:48.512 : --79--> 00001094_002.png | 33.49dB
25-12-12 11:51:50.148 : --80--> 00001110_001.png | 39.43dB
25-12-12 11:51:51.717 : --81--> 00001148_001.png | 36.55dB
25-12-12 11:51:53.314 : --82--> 00001157_005.png | 34.73dB
25-12-12 11:51:54.956 : --83--> 00001170_009.png | 39.86dB
25-12-12 11:51:56.546 : --84--> 00001170_037.png | 34.54dB
25-12-12 11:51:58.145 : --85--> 00001182_011.png | 38.56dB
25-12-12 11:51:59.745 : --86--> 00001187_000.png | 33.28dB
25-12-12 11:52:01.334 : --87--> 00001192_000.png | 36.37dB
25-12-12 11:52:02.933 : --88--> 00001194_004.png | 33.79dB
25-12-12 11:52:04.575 : --89--> 00001210_000.png | 35.80dB
25-12-12 11:52:06.179 : --90--> 00001236_000.png | 33.92dB
25-12-12 11:52:07.801 : --91--> 00001247_004.png | 38.77dB
25-12-12 11:52:09.436 : --92--> 00001250_010.png | 37.05dB
25-12-12 11:52:11.071 : --93--> 00001268_004.png | 40.33dB
25-12-12 11:52:12.693 : --94--> 00001278_011.png | 30.55dB
25-12-12 11:52:14.292 : --95--> 00001285_003.png | 32.47dB
25-12-12 11:52:15.869 : --96--> 00001294_000.png | 33.99dB
25-12-12 11:52:17.446 : --97--> 00001301_024.png | 31.66dB
25-12-12 11:52:19.049 : --98--> 00001304_006.png | 35.01dB
25-12-12 11:52:20.688 : --99--> 00001324_000.png | 38.55dB
25-12-12 11:52:22.272 : -100--> 00001330_004.png | 34.74dB
25-12-12 11:52:22.650 : <epoch:  0, iter:   1,000, Average PSNR : 34.93dB

25-12-12 11:52:43.315 : <epoch:  0, iter:   1,050, lr:1.000e-04> G_loss: 1.895e-02 
25-12-12 11:53:03.857 : <epoch:  0, iter:   1,100, lr:1.000e-04> G_loss: 1.390e-02 
25-12-12 11:53:24.288 : <epoch:  0, iter:   1,150, lr:1.000e-04> G_loss: 1.866e-02 
25-12-12 11:53:44.768 : <epoch:  0, iter:   1,200, lr:1.000e-04> G_loss: 2.393e-02 
25-12-12 11:54:05.318 : <epoch:  0, iter:   1,250, lr:1.000e-04> G_loss: 2.384e-02 
25-12-12 11:54:30.515 : <epoch:  1, iter:   1,300, lr:1.000e-04> G_loss: 1.144e-02 
25-12-12 11:54:51.309 : <epoch:  1, iter:   1,350, lr:1.000e-04> G_loss: 2.948e-02 
25-12-12 11:55:11.929 : <epoch:  1, iter:   1,400, lr:1.000e-04> G_loss: 8.175e-03 
25-12-12 11:55:32.429 : <epoch:  1, iter:   1,450, lr:1.000e-04> G_loss: 9.188e-03 
25-12-12 11:55:52.900 : <epoch:  1, iter:   1,500, lr:1.000e-04> G_loss: 1.325e-02 
25-12-12 11:55:52.900 : Saving the model.
25-12-12 11:55:56.746 : ---1--> 00000033_000.png | 33.16dB
25-12-12 11:55:58.300 : ---2--> 00000042_006.png | 31.53dB
25-12-12 11:55:59.865 : ---3--> 00000054_004.png | 35.05dB
25-12-12 11:56:01.449 : ---4--> 00000061_007.png | 31.17dB
25-12-12 11:56:03.017 : ---5--> 00000103_005.png | 32.93dB
25-12-12 11:56:04.614 : ---6--> 00000116_021.png | 33.66dB
25-12-12 11:56:06.257 : ---7--> 00000165_006.png | 34.83dB
25-12-12 11:56:07.848 : ---8--> 00000179_006.png | 34.61dB
25-12-12 11:56:09.452 : ---9--> 00000181_050.png | 31.98dB
25-12-12 11:56:11.091 : --10--> 00000211_024.png | 32.94dB
25-12-12 11:56:12.703 : --11--> 00000211_037.png | 35.09dB
25-12-12 11:56:14.271 : --12--> 00000246_017.png | 35.55dB
25-12-12 11:56:15.898 : --13--> 00000248_009.png | 31.65dB
25-12-12 11:56:17.483 : --14--> 00000248_022.png | 33.34dB
25-12-12 11:56:19.063 : --15--> 00000248_026.png | 33.53dB
25-12-12 11:56:20.742 : --16--> 00000255_001.png | 30.71dB
25-12-12 11:56:22.351 : --17--> 00000279_000.png | 33.10dB
25-12-12 11:56:23.931 : --18--> 00000289_007.png | 33.18dB
25-12-12 11:56:25.521 : --19--> 00000331_000.png | 35.49dB
25-12-12 11:56:27.149 : --20--> 00000339_000.png | 31.26dB
25-12-12 11:56:28.764 : --21--> 00000360_005.png | 33.44dB
25-12-12 11:56:30.373 : --22--> 00000381_004.png | 33.83dB
25-12-12 11:56:31.997 : --23--> 00000398_005.png | 32.87dB
25-12-12 11:56:33.633 : --24--> 00000398_007.png | 30.22dB
25-12-12 11:56:35.243 : --25--> 00000402_006.png | 31.49dB
25-12-12 11:56:36.847 : --26--> 00000417_002.png | 33.29dB
25-12-12 11:56:38.431 : --27--> 00000437_000.png | 33.26dB
25-12-12 11:56:40.032 : --28--> 00000440_000.png | 32.82dB
25-12-12 11:56:41.624 : --29--> 00000443_004.png | 31.36dB
25-12-12 11:56:43.197 : --30--> 00000446_000.png | 33.88dB
25-12-12 11:56:44.781 : --31--> 00000459_045.png | 30.36dB
25-12-12 11:56:46.396 : --32--> 00000468_006.png | 31.52dB
25-12-12 11:56:47.972 : --33--> 00000468_037.png | 33.14dB
25-12-12 11:56:49.552 : --34--> 00000468_047.png | 32.50dB
25-12-12 11:56:51.198 : --35--> 00000481_000.png | 35.00dB
25-12-12 11:56:52.779 : --36--> 00000491_009.png | 36.68dB
25-12-12 11:56:54.360 : --37--> 00000491_011.png | 34.80dB
25-12-12 11:56:55.947 : --38--> 00000491_014.png | 32.54dB
25-12-12 11:56:57.523 : --39--> 00000494_007.png | 31.34dB
25-12-12 11:56:59.118 : --40--> 00000500_006.png | 33.32dB
25-12-12 11:57:00.718 : --41--> 00000506_022.png | 32.40dB
25-12-12 11:57:02.323 : --42--> 00000521_000.png | 34.76dB
25-12-12 11:57:03.895 : --43--> 00000526_001.png | 33.19dB
25-12-12 11:57:05.483 : --44--> 00000533_003.png | 33.40dB
25-12-12 11:57:07.093 : --45--> 00000547_007.png | 33.37dB
25-12-12 11:57:08.693 : --46--> 00000556_003.png | 31.88dB
25-12-12 11:57:10.321 : --47--> 00000573_004.png | 30.89dB
25-12-12 11:57:11.912 : --48--> 00000591_008.png | 34.34dB
25-12-12 11:57:13.510 : --49--> 00000613_004.png | 30.87dB
25-12-12 11:57:15.112 : --50--> 00000623_001.png | 33.25dB
25-12-12 11:57:16.825 : --51--> 00000638_000.png | 33.19dB
25-12-12 11:57:18.434 : --52--> 00000659_001.png | 36.17dB
25-12-12 11:57:20.033 : --53--> 00000704_000.png | 34.69dB
25-12-12 11:57:21.667 : --54--> 00000720_000.png | 33.62dB
25-12-12 11:57:23.286 : --55--> 00000731_008.png | 33.84dB
25-12-12 11:57:24.865 : --56--> 00000743_002.png | 31.27dB
25-12-12 11:57:26.451 : --57--> 00000756_004.png | 35.38dB
25-12-12 11:57:28.031 : --58--> 00000766_010.png | 31.69dB
25-12-12 11:57:29.626 : --59--> 00000776_000.png | 33.83dB
25-12-12 11:57:31.237 : --60--> 00000777_000.png | 34.15dB
25-12-12 11:57:32.817 : --61--> 00000791_000.png | 35.40dB
25-12-12 11:57:34.422 : --62--> 00000798_027.png | 30.80dB
25-12-12 11:57:36.019 : --63--> 00000809_004.png | 33.04dB
25-12-12 11:57:37.602 : --64--> 00000827_003.png | 31.00dB
25-12-12 11:57:39.195 : --65--> 00000827_009.png | 32.23dB
25-12-12 11:57:40.782 : --66--> 00000830_002.png | 31.04dB
25-12-12 11:57:42.363 : --67--> 00000830_005.png | 37.73dB
25-12-12 11:57:43.953 : --68--> 00000853_001.png | 33.27dB
25-12-12 11:57:45.593 : --69--> 00000938_006.png | 31.15dB
25-12-12 11:57:47.213 : --70--> 00000949_000.png | 34.16dB
25-12-12 11:57:48.809 : --71--> 00001029_012.png | 33.25dB
25-12-12 11:57:50.445 : --72--> 00001031_003.png | 33.44dB
25-12-12 11:57:52.026 : --73--> 00001043_005.png | 34.65dB
25-12-12 11:57:53.607 : --74--> 00001075_013.png | 30.92dB
25-12-12 11:57:55.186 : --75--> 00001075_042.png | 33.88dB
25-12-12 11:57:56.806 : --76--> 00001086_000.png | 35.57dB
25-12-12 11:57:58.403 : --77--> 00001088_000.png | 33.69dB
25-12-12 11:58:00.005 : --78--> 00001093_012.png | 31.21dB
25-12-12 11:58:01.578 : --79--> 00001094_002.png | 33.64dB
25-12-12 11:58:03.147 : --80--> 00001110_001.png | 35.68dB
25-12-12 11:58:04.747 : --81--> 00001148_001.png | 33.49dB
25-12-12 11:58:06.364 : --82--> 00001157_005.png | 33.60dB
25-12-12 11:58:07.942 : --83--> 00001170_009.png | 34.14dB
25-12-12 11:58:09.522 : --84--> 00001170_037.png | 32.16dB
25-12-12 11:58:11.118 : --85--> 00001182_011.png | 35.25dB
25-12-12 11:58:12.686 : --86--> 00001187_000.png | 34.41dB
25-12-12 11:58:14.270 : --87--> 00001192_000.png | 33.01dB
25-12-12 11:58:15.863 : --88--> 00001194_004.png | 32.20dB
25-12-12 11:58:17.478 : --89--> 00001210_000.png | 33.54dB
25-12-12 11:58:19.087 : --90--> 00001236_000.png | 33.05dB
25-12-12 11:58:20.736 : --91--> 00001247_004.png | 35.29dB
25-12-12 11:58:22.356 : --92--> 00001250_010.png | 35.17dB
25-12-12 11:58:23.960 : --93--> 00001268_004.png | 36.06dB
25-12-12 11:58:25.543 : --94--> 00001278_011.png | 30.59dB
25-12-12 11:58:27.140 : --95--> 00001285_003.png | 32.60dB
25-12-12 11:58:28.740 : --96--> 00001294_000.png | 32.47dB
25-12-12 11:58:30.345 : --97--> 00001301_024.png | 31.40dB
25-12-12 11:58:31.921 : --98--> 00001304_006.png | 32.40dB
25-12-12 11:58:33.503 : --99--> 00001324_000.png | 35.66dB
25-12-12 11:58:35.082 : -100--> 00001330_004.png | 33.20dB
25-12-12 11:58:35.422 : <epoch:  1, iter:   1,500, Average PSNR : 33.24dB

25-12-12 11:58:56.089 : <epoch:  1, iter:   1,550, lr:1.000e-04> G_loss: 8.520e-03 
25-12-12 11:59:16.658 : <epoch:  1, iter:   1,600, lr:1.000e-04> G_loss: 7.312e-03 
25-12-12 11:59:37.160 : <epoch:  1, iter:   1,650, lr:1.000e-04> G_loss: 1.248e-02 
25-12-12 11:59:57.649 : <epoch:  1, iter:   1,700, lr:1.000e-04> G_loss: 1.119e-02 
25-12-12 12:00:18.232 : <epoch:  1, iter:   1,750, lr:1.000e-04> G_loss: 7.177e-03 
25-12-12 12:00:38.870 : <epoch:  1, iter:   1,800, lr:1.000e-04> G_loss: 1.228e-02 
25-12-12 12:00:59.467 : <epoch:  1, iter:   1,850, lr:1.000e-04> G_loss: 1.178e-02 
25-12-12 12:01:20.063 : <epoch:  1, iter:   1,900, lr:1.000e-04> G_loss: 9.256e-03 
25-12-12 12:01:40.619 : <epoch:  1, iter:   1,950, lr:1.000e-04> G_loss: 8.497e-03 
25-12-12 12:02:01.236 : <epoch:  1, iter:   2,000, lr:1.000e-04> G_loss: 1.102e-02 
25-12-12 12:02:01.236 : Saving the model.
25-12-12 12:02:05.722 : ---1--> 00000033_000.png | 36.49dB
25-12-12 12:02:07.838 : ---2--> 00000042_006.png | 32.74dB
25-12-12 12:02:09.410 : ---3--> 00000054_004.png | 38.40dB
25-12-12 12:02:11.574 : ---4--> 00000061_007.png | 31.86dB
25-12-12 12:02:13.170 : ---5--> 00000103_005.png | 36.25dB
25-12-12 12:02:15.318 : ---6--> 00000116_021.png | 35.39dB
25-12-12 12:02:16.913 : ---7--> 00000165_006.png | 36.69dB
25-12-12 12:02:19.034 : ---8--> 00000179_006.png | 37.16dB
25-12-12 12:02:20.643 : ---9--> 00000181_050.png | 33.32dB
25-12-12 12:02:22.779 : --10--> 00000211_024.png | 34.90dB
25-12-12 12:02:24.380 : --11--> 00000211_037.png | 35.80dB
25-12-12 12:02:26.700 : --12--> 00000246_017.png | 35.79dB
25-12-12 12:02:28.294 : --13--> 00000248_009.png | 33.06dB
25-12-12 12:02:30.466 : --14--> 00000248_022.png | 36.11dB
25-12-12 12:02:32.069 : --15--> 00000248_026.png | 37.00dB
25-12-12 12:02:34.239 : --16--> 00000255_001.png | 31.84dB
25-12-12 12:02:35.862 : --17--> 00000279_000.png | 36.27dB
25-12-12 12:02:38.027 : --18--> 00000289_007.png | 35.96dB
25-12-12 12:02:39.663 : --19--> 00000331_000.png | 36.52dB
25-12-12 12:02:41.805 : --20--> 00000339_000.png | 35.96dB
25-12-12 12:02:43.399 : --21--> 00000360_005.png | 36.84dB
25-12-12 12:02:45.521 : --22--> 00000381_004.png | 36.47dB
25-12-12 12:02:47.127 : --23--> 00000398_005.png | 36.09dB
25-12-12 12:02:49.270 : --24--> 00000398_007.png | 30.94dB
25-12-12 12:02:50.867 : --25--> 00000402_006.png | 32.33dB
25-12-12 12:02:53.001 : --26--> 00000417_002.png | 36.03dB
25-12-12 12:02:54.609 : --27--> 00000437_000.png | 35.65dB
25-12-12 12:02:56.751 : --28--> 00000440_000.png | 36.03dB
25-12-12 12:02:58.355 : --29--> 00000443_004.png | 31.95dB
25-12-12 12:03:00.501 : --30--> 00000446_000.png | 36.22dB
25-12-12 12:03:02.107 : --31--> 00000459_045.png | 31.08dB
25-12-12 12:03:04.251 : --32--> 00000468_006.png | 33.25dB
25-12-12 12:03:05.847 : --33--> 00000468_037.png | 36.78dB
25-12-12 12:03:07.985 : --34--> 00000468_047.png | 34.32dB
25-12-12 12:03:09.593 : --35--> 00000481_000.png | 36.37dB
25-12-12 12:03:11.773 : --36--> 00000491_009.png | 36.33dB
25-12-12 12:03:13.382 : --37--> 00000491_011.png | 35.95dB
25-12-12 12:03:15.540 : --38--> 00000491_014.png | 35.22dB
25-12-12 12:03:17.640 : --39--> 00000494_007.png | 34.72dB
25-12-12 12:03:19.868 : --40--> 00000500_006.png | 35.76dB
25-12-12 12:03:21.983 : --41--> 00000506_022.png | 33.80dB
25-12-12 12:03:24.127 : --42--> 00000521_000.png | 35.95dB
25-12-12 12:03:26.263 : --43--> 00000526_001.png | 36.59dB
25-12-12 12:03:28.467 : --44--> 00000533_003.png | 35.28dB
25-12-12 12:03:30.610 : --45--> 00000547_007.png | 35.91dB
25-12-12 12:03:32.833 : --46--> 00000556_003.png | 36.17dB
25-12-12 12:03:35.014 : --47--> 00000573_004.png | 32.08dB
25-12-12 12:03:37.199 : --48--> 00000591_008.png | 37.39dB
25-12-12 12:03:39.362 : --49--> 00000613_004.png | 32.73dB
25-12-12 12:03:41.618 : --50--> 00000623_001.png | 36.62dB
25-12-12 12:03:43.747 : --51--> 00000638_000.png | 36.10dB
25-12-12 12:03:45.974 : --52--> 00000659_001.png | 36.74dB
25-12-12 12:03:48.151 : --53--> 00000704_000.png | 36.83dB
25-12-12 12:03:50.370 : --54--> 00000720_000.png | 35.76dB
25-12-12 12:03:52.482 : --55--> 00000731_008.png | 36.21dB
25-12-12 12:03:54.674 : --56--> 00000743_002.png | 32.40dB
25-12-12 12:03:56.828 : --57--> 00000756_004.png | 36.01dB
25-12-12 12:03:59.076 : --58--> 00000766_010.png | 32.74dB
25-12-12 12:04:01.228 : --59--> 00000776_000.png | 34.51dB
25-12-12 12:04:03.472 : --60--> 00000777_000.png | 35.73dB
25-12-12 12:04:05.611 : --61--> 00000791_000.png | 37.49dB
25-12-12 12:04:07.833 : --62--> 00000798_027.png | 31.69dB
25-12-12 12:04:09.970 : --63--> 00000809_004.png | 35.77dB
25-12-12 12:04:12.178 : --64--> 00000827_003.png | 31.76dB
25-12-12 12:04:14.335 : --65--> 00000827_009.png | 33.36dB
25-12-12 12:04:16.507 : --66--> 00000830_002.png | 33.21dB
25-12-12 12:04:18.648 : --67--> 00000830_005.png | 36.32dB
25-12-12 12:04:20.844 : --68--> 00000853_001.png | 36.46dB
25-12-12 12:04:23.009 : --69--> 00000938_006.png | 32.97dB
25-12-12 12:04:25.179 : --70--> 00000949_000.png | 36.98dB
25-12-12 12:04:27.289 : --71--> 00001029_012.png | 36.32dB
25-12-12 12:04:29.509 : --72--> 00001031_003.png | 36.17dB
25-12-12 12:04:31.675 : --73--> 00001043_005.png | 36.00dB
25-12-12 12:04:33.865 : --74--> 00001075_013.png | 31.63dB
25-12-12 12:04:36.015 : --75--> 00001075_042.png | 36.65dB
25-12-12 12:04:38.184 : --76--> 00001086_000.png | 36.16dB
25-12-12 12:04:40.352 : --77--> 00001088_000.png | 36.07dB
25-12-12 12:04:42.551 : --78--> 00001093_012.png | 34.96dB
25-12-12 12:04:44.676 : --79--> 00001094_002.png | 34.43dB
25-12-12 12:04:46.871 : --80--> 00001110_001.png | 36.53dB
25-12-12 12:04:49.012 : --81--> 00001148_001.png | 35.79dB
25-12-12 12:04:51.233 : --82--> 00001157_005.png | 34.93dB
25-12-12 12:04:53.425 : --83--> 00001170_009.png | 37.11dB
25-12-12 12:04:55.680 : --84--> 00001170_037.png | 34.99dB
25-12-12 12:04:57.782 : --85--> 00001182_011.png | 37.22dB
25-12-12 12:04:59.969 : --86--> 00001187_000.png | 34.85dB
25-12-12 12:05:02.062 : --87--> 00001192_000.png | 36.46dB
25-12-12 12:05:04.238 : --88--> 00001194_004.png | 36.34dB
25-12-12 12:05:06.380 : --89--> 00001210_000.png | 35.12dB
25-12-12 12:05:08.586 : --90--> 00001236_000.png | 36.29dB
25-12-12 12:05:10.719 : --91--> 00001247_004.png | 36.76dB
25-12-12 12:05:12.896 : --92--> 00001250_010.png | 35.88dB
25-12-12 12:05:15.044 : --93--> 00001268_004.png | 36.86dB
25-12-12 12:05:17.272 : --94--> 00001278_011.png | 31.18dB
25-12-12 12:05:19.426 : --95--> 00001285_003.png | 32.85dB
25-12-12 12:05:21.602 : --96--> 00001294_000.png | 35.67dB
25-12-12 12:05:23.742 : --97--> 00001301_024.png | 32.21dB
25-12-12 12:05:25.911 : --98--> 00001304_006.png | 36.59dB
25-12-12 12:05:28.048 : --99--> 00001324_000.png | 36.35dB
25-12-12 12:05:30.312 : -100--> 00001330_004.png | 34.56dB
25-12-12 12:05:30.652 : <epoch:  1, iter:   2,000, Average PSNR : 35.20dB

25-12-12 12:05:56.076 : <epoch:  2, iter:   2,050, lr:1.000e-04> G_loss: 5.992e-03 
25-12-12 12:06:16.745 : <epoch:  2, iter:   2,100, lr:1.000e-04> G_loss: 7.469e-03 
25-12-12 12:06:37.349 : <epoch:  2, iter:   2,150, lr:1.000e-04> G_loss: 2.220e-02 
25-12-12 12:06:57.998 : <epoch:  2, iter:   2,200, lr:1.000e-04> G_loss: 9.821e-03 
25-12-12 12:07:18.556 : <epoch:  2, iter:   2,250, lr:1.000e-04> G_loss: 7.427e-03 
25-12-12 12:07:39.151 : <epoch:  2, iter:   2,300, lr:1.000e-04> G_loss: 1.606e-02 
25-12-12 12:07:59.725 : <epoch:  2, iter:   2,350, lr:1.000e-04> G_loss: 1.305e-02 
25-12-12 12:08:20.330 : <epoch:  2, iter:   2,400, lr:1.000e-04> G_loss: 7.468e-03 
25-12-12 12:08:40.936 : <epoch:  2, iter:   2,450, lr:1.000e-04> G_loss: 1.002e-02 
25-12-12 12:09:01.537 : <epoch:  2, iter:   2,500, lr:1.000e-04> G_loss: 6.614e-03 
25-12-12 12:09:01.537 : Saving the model.
25-12-12 12:09:05.346 : ---1--> 00000033_000.png | 39.36dB
25-12-12 12:09:06.931 : ---2--> 00000042_006.png | 34.20dB
25-12-12 12:09:08.524 : ---3--> 00000054_004.png | 42.73dB
25-12-12 12:09:10.109 : ---4--> 00000061_007.png | 33.13dB
25-12-12 12:09:11.685 : ---5--> 00000103_005.png | 39.21dB
25-12-12 12:09:13.286 : ---6--> 00000116_021.png | 38.87dB
25-12-12 12:09:14.847 : ---7--> 00000165_006.png | 40.50dB
25-12-12 12:09:16.429 : ---8--> 00000179_006.png | 42.20dB
25-12-12 12:09:18.010 : ---9--> 00000181_050.png | 34.90dB
25-12-12 12:09:19.603 : --10--> 00000211_024.png | 37.28dB
25-12-12 12:09:21.198 : --11--> 00000211_037.png | 40.38dB
25-12-12 12:09:22.759 : --12--> 00000246_017.png | 40.33dB
25-12-12 12:09:24.351 : --13--> 00000248_009.png | 34.73dB
25-12-12 12:09:25.935 : --14--> 00000248_022.png | 38.72dB
25-12-12 12:09:27.518 : --15--> 00000248_026.png | 40.57dB
25-12-12 12:09:29.126 : --16--> 00000255_001.png | 33.00dB
25-12-12 12:09:30.751 : --17--> 00000279_000.png | 39.25dB
25-12-12 12:09:32.346 : --18--> 00000289_007.png | 38.70dB
25-12-12 12:09:33.912 : --19--> 00000331_000.png | 42.10dB
25-12-12 12:09:35.477 : --20--> 00000339_000.png | 38.29dB
25-12-12 12:09:37.060 : --21--> 00000360_005.png | 40.34dB
25-12-12 12:09:38.676 : --22--> 00000381_004.png | 39.47dB
25-12-12 12:09:40.299 : --23--> 00000398_005.png | 38.81dB
25-12-12 12:09:41.875 : --24--> 00000398_007.png | 31.98dB
25-12-12 12:09:43.477 : --25--> 00000402_006.png | 33.70dB
25-12-12 12:09:45.056 : --26--> 00000417_002.png | 39.28dB
25-12-12 12:09:46.636 : --27--> 00000437_000.png | 38.31dB
25-12-12 12:09:48.237 : --28--> 00000440_000.png | 38.72dB
25-12-12 12:09:49.828 : --29--> 00000443_004.png | 33.33dB
25-12-12 12:09:51.411 : --30--> 00000446_000.png | 39.72dB
25-12-12 12:09:52.989 : --31--> 00000459_045.png | 32.09dB
25-12-12 12:09:54.552 : --32--> 00000468_006.png | 34.65dB
25-12-12 12:09:56.114 : --33--> 00000468_037.png | 39.28dB
25-12-12 12:09:57.704 : --34--> 00000468_047.png | 37.14dB
25-12-12 12:09:59.307 : --35--> 00000481_000.png | 39.62dB
25-12-12 12:10:00.880 : --36--> 00000491_009.png | 40.49dB
25-12-12 12:10:02.464 : --37--> 00000491_011.png | 39.71dB
25-12-12 12:10:04.047 : --38--> 00000491_014.png | 37.57dB
25-12-12 12:10:05.648 : --39--> 00000494_007.png | 36.78dB
25-12-12 12:10:07.227 : --40--> 00000500_006.png | 38.80dB
25-12-12 12:10:08.804 : --41--> 00000506_022.png | 35.54dB
25-12-12 12:10:10.385 : --42--> 00000521_000.png | 39.99dB
25-12-12 12:10:11.968 : --43--> 00000526_001.png | 39.30dB
25-12-12 12:10:13.545 : --44--> 00000533_003.png | 37.58dB
25-12-12 12:10:15.127 : --45--> 00000547_007.png | 38.69dB
25-12-12 12:10:16.720 : --46--> 00000556_003.png | 38.73dB
25-12-12 12:10:18.301 : --47--> 00000573_004.png | 33.33dB
25-12-12 12:10:19.878 : --48--> 00000591_008.png | 40.79dB
25-12-12 12:10:21.461 : --49--> 00000613_004.png | 34.17dB
25-12-12 12:10:23.067 : --50--> 00000623_001.png | 39.28dB
25-12-12 12:10:24.658 : --51--> 00000638_000.png | 39.20dB
25-12-12 12:10:26.233 : --52--> 00000659_001.png | 42.72dB
25-12-12 12:10:27.815 : --53--> 00000704_000.png | 40.35dB
25-12-12 12:10:29.388 : --54--> 00000720_000.png | 38.97dB
25-12-12 12:10:30.979 : --55--> 00000731_008.png | 39.07dB
25-12-12 12:10:32.594 : --56--> 00000743_002.png | 33.81dB
25-12-12 12:10:34.192 : --57--> 00000756_004.png | 38.68dB
25-12-12 12:10:35.768 : --58--> 00000766_010.png | 34.08dB
25-12-12 12:10:37.353 : --59--> 00000776_000.png | 36.74dB
25-12-12 12:10:38.934 : --60--> 00000777_000.png | 38.16dB
25-12-12 12:10:40.528 : --61--> 00000791_000.png | 41.80dB
25-12-12 12:10:42.132 : --62--> 00000798_027.png | 32.85dB
25-12-12 12:10:43.749 : --63--> 00000809_004.png | 38.74dB
25-12-12 12:10:45.346 : --64--> 00000827_003.png | 32.98dB
25-12-12 12:10:46.945 : --65--> 00000827_009.png | 35.33dB
25-12-12 12:10:48.543 : --66--> 00000830_002.png | 34.56dB
25-12-12 12:10:50.139 : --67--> 00000830_005.png | 43.28dB
25-12-12 12:10:51.731 : --68--> 00000853_001.png | 40.45dB
25-12-12 12:10:53.327 : --69--> 00000938_006.png | 34.18dB
25-12-12 12:10:54.928 : --70--> 00000949_000.png | 43.97dB
25-12-12 12:10:56.525 : --71--> 00001029_012.png | 39.54dB
25-12-12 12:10:58.106 : --72--> 00001031_003.png | 38.77dB
25-12-12 12:10:59.705 : --73--> 00001043_005.png | 39.89dB
25-12-12 12:11:01.289 : --74--> 00001075_013.png | 32.86dB
25-12-12 12:11:02.870 : --75--> 00001075_042.png | 40.38dB
25-12-12 12:11:04.465 : --76--> 00001086_000.png | 41.41dB
25-12-12 12:11:06.070 : --77--> 00001088_000.png | 38.87dB
25-12-12 12:11:07.653 : --78--> 00001093_012.png | 36.99dB
25-12-12 12:11:09.232 : --79--> 00001094_002.png | 36.95dB
25-12-12 12:11:10.817 : --80--> 00001110_001.png | 42.07dB
25-12-12 12:11:12.414 : --81--> 00001148_001.png | 39.66dB
25-12-12 12:11:14.011 : --82--> 00001157_005.png | 36.69dB
25-12-12 12:11:15.595 : --83--> 00001170_009.png | 44.41dB
25-12-12 12:11:17.190 : --84--> 00001170_037.png | 37.47dB
25-12-12 12:11:18.767 : --85--> 00001182_011.png | 41.28dB
25-12-12 12:11:20.348 : --86--> 00001187_000.png | 37.69dB
25-12-12 12:11:21.930 : --87--> 00001192_000.png | 39.94dB
25-12-12 12:11:23.533 : --88--> 00001194_004.png | 39.04dB
25-12-12 12:11:25.130 : --89--> 00001210_000.png | 38.41dB
25-12-12 12:11:26.730 : --90--> 00001236_000.png | 38.89dB
25-12-12 12:11:28.304 : --91--> 00001247_004.png | 42.73dB
25-12-12 12:11:29.884 : --92--> 00001250_010.png | 41.41dB
25-12-12 12:11:31.479 : --93--> 00001268_004.png | 43.94dB
25-12-12 12:11:33.041 : --94--> 00001278_011.png | 32.35dB
25-12-12 12:11:34.617 : --95--> 00001285_003.png | 34.66dB
25-12-12 12:11:36.217 : --96--> 00001294_000.png | 37.90dB
25-12-12 12:11:37.779 : --97--> 00001301_024.png | 33.58dB
25-12-12 12:11:39.357 : --98--> 00001304_006.png | 39.46dB
25-12-12 12:11:40.950 : --99--> 00001324_000.png | 40.73dB
25-12-12 12:11:42.574 : -100--> 00001330_004.png | 37.18dB
25-12-12 12:11:42.920 : <epoch:  2, iter:   2,500, Average PSNR : 38.21dB

25-12-12 12:12:03.565 : <epoch:  2, iter:   2,550, lr:1.000e-04> G_loss: 7.250e-03 
25-12-12 12:12:24.202 : <epoch:  2, iter:   2,600, lr:1.000e-04> G_loss: 5.771e-03 
25-12-12 12:12:44.768 : <epoch:  2, iter:   2,650, lr:1.000e-04> G_loss: 1.332e-02 
25-12-12 12:13:05.376 : <epoch:  2, iter:   2,700, lr:1.000e-04> G_loss: 6.929e-03 
25-12-12 12:13:25.917 : <epoch:  2, iter:   2,750, lr:1.000e-04> G_loss: 6.740e-03 
25-12-12 12:13:51.295 : <epoch:  3, iter:   2,800, lr:1.000e-04> G_loss: 7.783e-03 
25-12-12 12:14:11.823 : <epoch:  3, iter:   2,850, lr:1.000e-04> G_loss: 7.440e-03 
25-12-12 12:14:32.581 : <epoch:  3, iter:   2,900, lr:1.000e-04> G_loss: 6.266e-03 
25-12-12 12:14:53.183 : <epoch:  3, iter:   2,950, lr:1.000e-04> G_loss: 9.625e-03 
25-12-12 12:15:13.638 : <epoch:  3, iter:   3,000, lr:1.000e-04> G_loss: 1.063e-02 
25-12-12 12:15:13.639 : Saving the model.
25-12-12 12:15:17.501 : ---1--> 00000033_000.png | 39.48dB
25-12-12 12:15:19.064 : ---2--> 00000042_006.png | 34.38dB
25-12-12 12:15:20.673 : ---3--> 00000054_004.png | 43.09dB
25-12-12 12:15:22.250 : ---4--> 00000061_007.png | 33.24dB
25-12-12 12:15:23.824 : ---5--> 00000103_005.png | 39.30dB
25-12-12 12:15:25.445 : ---6--> 00000116_021.png | 38.94dB
25-12-12 12:15:27.019 : ---7--> 00000165_006.png | 40.55dB
25-12-12 12:15:28.593 : ---8--> 00000179_006.png | 42.42dB
25-12-12 12:15:30.171 : ---9--> 00000181_050.png | 35.03dB
25-12-12 12:15:31.765 : --10--> 00000211_024.png | 37.38dB
25-12-12 12:15:33.332 : --11--> 00000211_037.png | 40.53dB
25-12-12 12:15:34.908 : --12--> 00000246_017.png | 40.37dB
25-12-12 12:15:36.508 : --13--> 00000248_009.png | 34.82dB
25-12-12 12:15:38.091 : --14--> 00000248_022.png | 38.72dB
25-12-12 12:15:39.692 : --15--> 00000248_026.png | 40.81dB
25-12-12 12:15:41.295 : --16--> 00000255_001.png | 33.15dB
25-12-12 12:15:42.883 : --17--> 00000279_000.png | 39.31dB
25-12-12 12:15:44.495 : --18--> 00000289_007.png | 38.82dB
25-12-12 12:15:46.100 : --19--> 00000331_000.png | 42.21dB
25-12-12 12:15:47.695 : --20--> 00000339_000.png | 38.37dB
25-12-12 12:15:49.295 : --21--> 00000360_005.png | 40.59dB
25-12-12 12:15:50.895 : --22--> 00000381_004.png | 39.58dB
25-12-12 12:15:52.493 : --23--> 00000398_005.png | 38.95dB
25-12-12 12:15:54.072 : --24--> 00000398_007.png | 32.08dB
25-12-12 12:15:55.654 : --25--> 00000402_006.png | 33.76dB
25-12-12 12:15:57.249 : --26--> 00000417_002.png | 39.32dB
25-12-12 12:15:58.831 : --27--> 00000437_000.png | 38.49dB
25-12-12 12:16:00.429 : --28--> 00000440_000.png | 38.85dB
25-12-12 12:16:02.004 : --29--> 00000443_004.png | 33.44dB
25-12-12 12:16:03.588 : --30--> 00000446_000.png | 39.82dB
25-12-12 12:16:05.167 : --31--> 00000459_045.png | 32.21dB
25-12-12 12:16:06.746 : --32--> 00000468_006.png | 34.73dB
25-12-12 12:16:08.321 : --33--> 00000468_037.png | 39.31dB
25-12-12 12:16:09.901 : --34--> 00000468_047.png | 37.27dB
25-12-12 12:16:11.482 : --35--> 00000481_000.png | 39.45dB
25-12-12 12:16:13.058 : --36--> 00000491_009.png | 40.51dB
25-12-12 12:16:14.637 : --37--> 00000491_011.png | 39.72dB
25-12-12 12:16:16.219 : --38--> 00000491_014.png | 37.65dB
25-12-12 12:16:17.797 : --39--> 00000494_007.png | 36.94dB
25-12-12 12:16:19.377 : --40--> 00000500_006.png | 38.88dB
25-12-12 12:16:20.950 : --41--> 00000506_022.png | 35.67dB
25-12-12 12:16:22.532 : --42--> 00000521_000.png | 40.14dB
25-12-12 12:16:24.134 : --43--> 00000526_001.png | 39.34dB
25-12-12 12:16:25.733 : --44--> 00000533_003.png | 37.69dB
25-12-12 12:16:27.329 : --45--> 00000547_007.png | 38.87dB
25-12-12 12:16:28.925 : --46--> 00000556_003.png | 38.91dB
25-12-12 12:16:30.525 : --47--> 00000573_004.png | 33.44dB
25-12-12 12:16:32.104 : --48--> 00000591_008.png | 40.91dB
25-12-12 12:16:33.700 : --49--> 00000613_004.png | 34.41dB
25-12-12 12:16:35.305 : --50--> 00000623_001.png | 39.32dB
25-12-12 12:16:36.904 : --51--> 00000638_000.png | 39.26dB
25-12-12 12:16:38.487 : --52--> 00000659_001.png | 42.92dB
25-12-12 12:16:40.102 : --53--> 00000704_000.png | 40.52dB
25-12-12 12:16:41.688 : --54--> 00000720_000.png | 39.04dB
25-12-12 12:16:43.273 : --55--> 00000731_008.png | 39.12dB
25-12-12 12:16:44.849 : --56--> 00000743_002.png | 33.88dB
25-12-12 12:16:46.429 : --57--> 00000756_004.png | 38.73dB
25-12-12 12:16:48.025 : --58--> 00000766_010.png | 34.18dB
25-12-12 12:16:49.622 : --59--> 00000776_000.png | 36.90dB
25-12-12 12:16:51.232 : --60--> 00000777_000.png | 38.17dB
25-12-12 12:16:52.810 : --61--> 00000791_000.png | 42.17dB
25-12-12 12:16:54.389 : --62--> 00000798_027.png | 32.92dB
25-12-12 12:16:55.970 : --63--> 00000809_004.png | 38.88dB
25-12-12 12:16:57.568 : --64--> 00000827_003.png | 33.04dB
25-12-12 12:16:59.146 : --65--> 00000827_009.png | 35.49dB
25-12-12 12:17:00.724 : --66--> 00000830_002.png | 34.70dB
25-12-12 12:17:02.295 : --67--> 00000830_005.png | 43.53dB
25-12-12 12:17:03.880 : --68--> 00000853_001.png | 40.61dB
25-12-12 12:17:05.458 : --69--> 00000938_006.png | 34.41dB
25-12-12 12:17:07.038 : --70--> 00000949_000.png | 44.08dB
25-12-12 12:17:08.636 : --71--> 00001029_012.png | 39.59dB
25-12-12 12:17:10.213 : --72--> 00001031_003.png | 38.94dB
25-12-12 12:17:11.791 : --73--> 00001043_005.png | 40.01dB
25-12-12 12:17:13.371 : --74--> 00001075_013.png | 32.98dB
25-12-12 12:17:14.950 : --75--> 00001075_042.png | 40.58dB
25-12-12 12:17:16.526 : --76--> 00001086_000.png | 41.58dB
25-12-12 12:17:18.107 : --77--> 00001088_000.png | 39.00dB
25-12-12 12:17:19.710 : --78--> 00001093_012.png | 37.15dB
25-12-12 12:17:21.285 : --79--> 00001094_002.png | 36.99dB
25-12-12 12:17:22.856 : --80--> 00001110_001.png | 42.21dB
25-12-12 12:17:24.445 : --81--> 00001148_001.png | 39.83dB
25-12-12 12:17:26.043 : --82--> 00001157_005.png | 36.73dB
25-12-12 12:17:27.641 : --83--> 00001170_009.png | 44.59dB
25-12-12 12:17:29.245 : --84--> 00001170_037.png | 37.51dB
25-12-12 12:17:30.839 : --85--> 00001182_011.png | 41.55dB
25-12-12 12:17:32.438 : --86--> 00001187_000.png | 37.77dB
25-12-12 12:17:34.019 : --87--> 00001192_000.png | 40.06dB
25-12-12 12:17:35.626 : --88--> 00001194_004.png | 39.00dB
25-12-12 12:17:37.221 : --89--> 00001210_000.png | 38.36dB
25-12-12 12:17:38.799 : --90--> 00001236_000.png | 38.95dB
25-12-12 12:17:40.377 : --91--> 00001247_004.png | 42.95dB
25-12-12 12:17:41.960 : --92--> 00001250_010.png | 41.56dB
25-12-12 12:17:43.535 : --93--> 00001268_004.png | 44.14dB
25-12-12 12:17:45.107 : --94--> 00001278_011.png | 32.46dB
25-12-12 12:17:46.679 : --95--> 00001285_003.png | 34.73dB
25-12-12 12:17:48.262 : --96--> 00001294_000.png | 38.06dB
25-12-12 12:17:49.861 : --97--> 00001301_024.png | 33.68dB
25-12-12 12:17:51.466 : --98--> 00001304_006.png | 39.58dB
25-12-12 12:17:53.047 : --99--> 00001324_000.png | 40.94dB
25-12-12 12:17:54.606 : -100--> 00001330_004.png | 37.28dB
25-12-12 12:17:54.943 : <epoch:  3, iter:   3,000, Average PSNR : 38.33dB

25-12-12 12:18:15.599 : <epoch:  3, iter:   3,050, lr:1.000e-04> G_loss: 7.533e-03 
25-12-12 12:18:36.197 : <epoch:  3, iter:   3,100, lr:1.000e-04> G_loss: 7.889e-03 
25-12-12 12:18:56.702 : <epoch:  3, iter:   3,150, lr:1.000e-04> G_loss: 1.369e-02 
25-12-12 12:19:17.184 : <epoch:  3, iter:   3,200, lr:1.000e-04> G_loss: 4.424e-03 
25-12-12 12:19:37.688 : <epoch:  3, iter:   3,250, lr:1.000e-04> G_loss: 8.225e-03 
25-12-12 12:19:58.175 : <epoch:  3, iter:   3,300, lr:1.000e-04> G_loss: 1.196e-02 
25-12-12 12:20:18.702 : <epoch:  3, iter:   3,350, lr:1.000e-04> G_loss: 7.471e-03 
25-12-12 12:20:39.210 : <epoch:  3, iter:   3,400, lr:1.000e-04> G_loss: 7.605e-03 
25-12-12 12:20:59.741 : <epoch:  3, iter:   3,450, lr:1.000e-04> G_loss: 9.004e-03 
25-12-12 12:21:20.323 : <epoch:  3, iter:   3,500, lr:1.000e-04> G_loss: 7.754e-03 
25-12-12 12:21:20.324 : Saving the model.
25-12-12 12:21:24.308 : ---1--> 00000033_000.png | 39.23dB
25-12-12 12:21:25.891 : ---2--> 00000042_006.png | 34.32dB
25-12-12 12:21:27.468 : ---3--> 00000054_004.png | 40.96dB
25-12-12 12:21:29.096 : ---4--> 00000061_007.png | 33.24dB
25-12-12 12:21:30.724 : ---5--> 00000103_005.png | 38.88dB
25-12-12 12:21:32.298 : ---6--> 00000116_021.png | 38.65dB
25-12-12 12:21:33.877 : ---7--> 00000165_006.png | 39.72dB
25-12-12 12:21:35.474 : ---8--> 00000179_006.png | 42.00dB
25-12-12 12:21:37.057 : ---9--> 00000181_050.png | 35.00dB
25-12-12 12:21:38.641 : --10--> 00000211_024.png | 37.26dB
25-12-12 12:21:40.269 : --11--> 00000211_037.png | 40.63dB
25-12-12 12:21:41.855 : --12--> 00000246_017.png | 40.13dB
25-12-12 12:21:43.428 : --13--> 00000248_009.png | 34.75dB
25-12-12 12:21:45.015 : --14--> 00000248_022.png | 38.49dB
25-12-12 12:21:46.611 : --15--> 00000248_026.png | 39.87dB
25-12-12 12:21:48.185 : --16--> 00000255_001.png | 33.20dB
25-12-12 12:21:49.776 : --17--> 00000279_000.png | 38.95dB
25-12-12 12:21:51.361 : --18--> 00000289_007.png | 38.45dB
25-12-12 12:21:52.984 : --19--> 00000331_000.png | 41.25dB
25-12-12 12:21:54.585 : --20--> 00000339_000.png | 38.03dB
25-12-12 12:21:56.166 : --21--> 00000360_005.png | 39.67dB
25-12-12 12:21:57.741 : --22--> 00000381_004.png | 39.28dB
25-12-12 12:21:59.342 : --23--> 00000398_005.png | 38.53dB
25-12-12 12:22:00.936 : --24--> 00000398_007.png | 32.08dB
25-12-12 12:22:02.520 : --25--> 00000402_006.png | 33.76dB
25-12-12 12:22:04.119 : --26--> 00000417_002.png | 39.10dB
25-12-12 12:22:05.702 : --27--> 00000437_000.png | 38.22dB
25-12-12 12:22:07.299 : --28--> 00000440_000.png | 38.50dB
25-12-12 12:22:08.929 : --29--> 00000443_004.png | 33.43dB
25-12-12 12:22:10.515 : --30--> 00000446_000.png | 39.45dB
25-12-12 12:22:12.101 : --31--> 00000459_045.png | 32.26dB
25-12-12 12:22:13.686 : --32--> 00000468_006.png | 34.78dB
25-12-12 12:22:15.341 : --33--> 00000468_037.png | 39.19dB
25-12-12 12:22:16.943 : --34--> 00000468_047.png | 37.22dB
25-12-12 12:22:18.557 : --35--> 00000481_000.png | 39.07dB
25-12-12 12:22:20.163 : --36--> 00000491_009.png | 40.91dB
25-12-12 12:22:21.800 : --37--> 00000491_011.png | 39.57dB
25-12-12 12:22:23.444 : --38--> 00000491_014.png | 37.61dB
25-12-12 12:22:25.051 : --39--> 00000494_007.png | 36.82dB
25-12-12 12:22:26.678 : --40--> 00000500_006.png | 38.58dB
25-12-12 12:22:28.333 : --41--> 00000506_022.png | 35.72dB
25-12-12 12:22:30.022 : --42--> 00000521_000.png | 39.49dB
25-12-12 12:22:31.616 : --43--> 00000526_001.png | 39.05dB
25-12-12 12:22:33.207 : --44--> 00000533_003.png | 37.52dB
25-12-12 12:22:34.798 : --45--> 00000547_007.png | 38.49dB
25-12-12 12:22:36.411 : --46--> 00000556_003.png | 38.60dB
25-12-12 12:22:38.052 : --47--> 00000573_004.png | 33.42dB
25-12-12 12:22:39.661 : --48--> 00000591_008.png | 40.53dB
25-12-12 12:22:41.269 : --49--> 00000613_004.png | 34.54dB
25-12-12 12:22:42.874 : --50--> 00000623_001.png | 39.08dB
25-12-12 12:22:44.444 : --51--> 00000638_000.png | 38.93dB
25-12-12 12:22:46.048 : --52--> 00000659_001.png | 41.63dB
25-12-12 12:22:47.626 : --53--> 00000704_000.png | 39.79dB
25-12-12 12:22:49.247 : --54--> 00000720_000.png | 38.81dB
25-12-12 12:22:50.843 : --55--> 00000731_008.png | 38.95dB
25-12-12 12:22:52.421 : --56--> 00000743_002.png | 34.00dB
25-12-12 12:22:54.039 : --57--> 00000756_004.png | 38.23dB
25-12-12 12:22:55.640 : --58--> 00000766_010.png | 34.16dB
25-12-12 12:22:57.225 : --59--> 00000776_000.png | 36.61dB
25-12-12 12:22:58.827 : --60--> 00000777_000.png | 37.80dB
25-12-12 12:23:00.493 : --61--> 00000791_000.png | 40.86dB
25-12-12 12:23:02.178 : --62--> 00000798_027.png | 32.94dB
25-12-12 12:23:03.792 : --63--> 00000809_004.png | 38.70dB
25-12-12 12:23:05.367 : --64--> 00000827_003.png | 33.06dB
25-12-12 12:23:06.965 : --65--> 00000827_009.png | 35.54dB
25-12-12 12:23:08.553 : --66--> 00000830_002.png | 34.64dB
25-12-12 12:23:10.195 : --67--> 00000830_005.png | 43.70dB
25-12-12 12:23:11.763 : --68--> 00000853_001.png | 39.92dB
25-12-12 12:23:13.344 : --69--> 00000938_006.png | 34.39dB
25-12-12 12:23:14.940 : --70--> 00000949_000.png | 42.79dB
25-12-12 12:23:16.518 : --71--> 00001029_012.png | 39.32dB
25-12-12 12:23:18.120 : --72--> 00001031_003.png | 38.43dB
25-12-12 12:23:19.723 : --73--> 00001043_005.png | 39.81dB
25-12-12 12:23:21.353 : --74--> 00001075_013.png | 33.04dB
25-12-12 12:23:22.963 : --75--> 00001075_042.png | 39.63dB
25-12-12 12:23:24.575 : --76--> 00001086_000.png | 41.55dB
25-12-12 12:23:26.299 : --77--> 00001088_000.png | 38.61dB
25-12-12 12:23:27.960 : --78--> 00001093_012.png | 37.00dB
25-12-12 12:23:29.591 : --79--> 00001094_002.png | 37.11dB
25-12-12 12:23:31.204 : --80--> 00001110_001.png | 41.33dB
25-12-12 12:23:32.811 : --81--> 00001148_001.png | 39.36dB
25-12-12 12:23:34.405 : --82--> 00001157_005.png | 36.29dB
25-12-12 12:23:36.082 : --83--> 00001170_009.png | 43.02dB
25-12-12 12:23:37.749 : --84--> 00001170_037.png | 37.29dB
25-12-12 12:23:39.363 : --85--> 00001182_011.png | 40.44dB
25-12-12 12:23:40.942 : --86--> 00001187_000.png | 37.64dB
25-12-12 12:23:42.556 : --87--> 00001192_000.png | 39.53dB
25-12-12 12:23:44.158 : --88--> 00001194_004.png | 38.80dB
25-12-12 12:23:45.763 : --89--> 00001210_000.png | 38.14dB
25-12-12 12:23:47.363 : --90--> 00001236_000.png | 38.67dB
25-12-12 12:23:48.993 : --91--> 00001247_004.png | 41.93dB
25-12-12 12:23:50.618 : --92--> 00001250_010.png | 41.33dB
25-12-12 12:23:52.219 : --93--> 00001268_004.png | 42.91dB
25-12-12 12:23:53.828 : --94--> 00001278_011.png | 32.52dB
25-12-12 12:23:55.404 : --95--> 00001285_003.png | 34.74dB
25-12-12 12:23:57.010 : --96--> 00001294_000.png | 37.74dB
25-12-12 12:23:58.610 : --97--> 00001301_024.png | 33.72dB
25-12-12 12:24:00.264 : --98--> 00001304_006.png | 39.18dB
25-12-12 12:24:01.853 : --99--> 00001324_000.png | 40.04dB
25-12-12 12:24:03.448 : -100--> 00001330_004.png | 37.14dB
25-12-12 12:24:03.784 : <epoch:  3, iter:   3,500, Average PSNR : 37.99dB

25-12-12 12:24:24.439 : <epoch:  3, iter:   3,550, lr:1.000e-04> G_loss: 8.891e-03 
25-12-12 12:24:49.639 : <epoch:  4, iter:   3,600, lr:1.000e-04> G_loss: 6.340e-03 
25-12-12 12:25:10.296 : <epoch:  4, iter:   3,650, lr:1.000e-04> G_loss: 1.140e-02 
25-12-12 12:25:31.082 : <epoch:  4, iter:   3,700, lr:1.000e-04> G_loss: 6.041e-03 
25-12-12 12:25:51.673 : <epoch:  4, iter:   3,750, lr:1.000e-04> G_loss: 6.816e-03 
25-12-12 12:26:12.147 : <epoch:  4, iter:   3,800, lr:1.000e-04> G_loss: 1.158e-02 
25-12-12 12:26:32.610 : <epoch:  4, iter:   3,850, lr:1.000e-04> G_loss: 7.748e-03 
25-12-12 12:26:53.165 : <epoch:  4, iter:   3,900, lr:1.000e-04> G_loss: 6.833e-03 
25-12-12 12:27:13.738 : <epoch:  4, iter:   3,950, lr:1.000e-04> G_loss: 1.057e-02 
25-12-12 12:27:34.350 : <epoch:  4, iter:   4,000, lr:1.000e-04> G_loss: 7.159e-03 
25-12-12 12:27:34.351 : Saving the model.
25-12-12 12:27:38.504 : ---1--> 00000033_000.png | 38.65dB
25-12-12 12:27:40.092 : ---2--> 00000042_006.png | 34.10dB
25-12-12 12:27:41.688 : ---3--> 00000054_004.png | 40.17dB
25-12-12 12:27:43.336 : ---4--> 00000061_007.png | 33.00dB
25-12-12 12:27:44.965 : ---5--> 00000103_005.png | 38.31dB
25-12-12 12:27:46.684 : ---6--> 00000116_021.png | 37.83dB
25-12-12 12:27:48.581 : ---7--> 00000165_006.png | 38.96dB
25-12-12 12:27:50.518 : ---8--> 00000179_006.png | 40.64dB
25-12-12 12:27:52.254 : ---9--> 00000181_050.png | 34.69dB
25-12-12 12:27:53.897 : --10--> 00000211_024.png | 36.92dB
25-12-12 12:27:55.656 : --11--> 00000211_037.png | 39.20dB
25-12-12 12:27:57.438 : --12--> 00000246_017.png | 38.88dB
25-12-12 12:27:59.080 : --13--> 00000248_009.png | 34.42dB
25-12-12 12:28:00.909 : --14--> 00000248_022.png | 38.12dB
25-12-12 12:28:02.696 : --15--> 00000248_026.png | 39.23dB
25-12-12 12:28:04.324 : --16--> 00000255_001.png | 33.05dB
25-12-12 12:28:05.951 : --17--> 00000279_000.png | 38.44dB
25-12-12 12:28:07.931 : --18--> 00000289_007.png | 38.01dB
25-12-12 12:28:09.663 : --19--> 00000331_000.png | 39.76dB
25-12-12 12:28:11.720 : --20--> 00000339_000.png | 37.78dB
25-12-12 12:28:13.381 : --21--> 00000360_005.png | 39.10dB
25-12-12 12:28:15.105 : --22--> 00000381_004.png | 38.61dB
25-12-12 12:28:17.326 : --23--> 00000398_005.png | 37.99dB
25-12-12 12:28:19.278 : --24--> 00000398_007.png | 31.95dB
25-12-12 12:28:21.031 : --25--> 00000402_006.png | 33.51dB
25-12-12 12:28:22.808 : --26--> 00000417_002.png | 38.54dB
25-12-12 12:28:24.552 : --27--> 00000437_000.png | 37.62dB
25-12-12 12:28:26.770 : --28--> 00000440_000.png | 38.08dB
25-12-12 12:28:28.401 : --29--> 00000443_004.png | 33.16dB
25-12-12 12:28:30.307 : --30--> 00000446_000.png | 38.67dB
25-12-12 12:28:32.012 : --31--> 00000459_045.png | 32.03dB
25-12-12 12:28:33.860 : --32--> 00000468_006.png | 34.55dB
25-12-12 12:28:35.853 : --33--> 00000468_037.png | 38.72dB
25-12-12 12:28:37.538 : --34--> 00000468_047.png | 36.60dB
25-12-12 12:28:39.339 : --35--> 00000481_000.png | 37.91dB
25-12-12 12:28:41.041 : --36--> 00000491_009.png | 39.47dB
25-12-12 12:28:42.980 : --37--> 00000491_011.png | 38.84dB
25-12-12 12:28:44.616 : --38--> 00000491_014.png | 37.03dB
25-12-12 12:28:46.467 : --39--> 00000494_007.png | 36.49dB
25-12-12 12:28:48.205 : --40--> 00000500_006.png | 37.97dB
25-12-12 12:28:49.830 : --41--> 00000506_022.png | 35.36dB
25-12-12 12:28:51.469 : --42--> 00000521_000.png | 38.44dB
25-12-12 12:28:53.155 : --43--> 00000526_001.png | 38.77dB
25-12-12 12:28:54.794 : --44--> 00000533_003.png | 37.03dB
25-12-12 12:28:56.445 : --45--> 00000547_007.png | 38.03dB
25-12-12 12:28:58.174 : --46--> 00000556_003.png | 38.09dB
25-12-12 12:29:00.000 : --47--> 00000573_004.png | 33.22dB
25-12-12 12:29:01.697 : --48--> 00000591_008.png | 39.69dB
25-12-12 12:29:03.337 : --49--> 00000613_004.png | 34.08dB
25-12-12 12:29:05.173 : --50--> 00000623_001.png | 38.73dB
25-12-12 12:29:06.810 : --51--> 00000638_000.png | 38.43dB
25-12-12 12:29:08.539 : --52--> 00000659_001.png | 40.07dB
25-12-12 12:29:10.316 : --53--> 00000704_000.png | 39.07dB
25-12-12 12:29:12.060 : --54--> 00000720_000.png | 38.11dB
25-12-12 12:29:13.793 : --55--> 00000731_008.png | 38.33dB
25-12-12 12:29:15.702 : --56--> 00000743_002.png | 33.70dB
25-12-12 12:29:17.540 : --57--> 00000756_004.png | 37.40dB
25-12-12 12:29:19.389 : --58--> 00000766_010.png | 33.97dB
25-12-12 12:29:21.089 : --59--> 00000776_000.png | 35.98dB
25-12-12 12:29:22.780 : --60--> 00000777_000.png | 37.08dB
25-12-12 12:29:24.632 : --61--> 00000791_000.png | 39.91dB
25-12-12 12:29:26.563 : --62--> 00000798_027.png | 32.71dB
25-12-12 12:29:28.236 : --63--> 00000809_004.png | 38.06dB
25-12-12 12:29:30.016 : --64--> 00000827_003.png | 32.87dB
25-12-12 12:29:31.768 : --65--> 00000827_009.png | 35.15dB
25-12-12 12:29:33.640 : --66--> 00000830_002.png | 34.43dB
25-12-12 12:29:35.493 : --67--> 00000830_005.png | 40.76dB
25-12-12 12:29:37.798 : --68--> 00000853_001.png | 38.98dB
25-12-12 12:29:39.535 : --69--> 00000938_006.png | 34.13dB
25-12-12 12:29:41.336 : --70--> 00000949_000.png | 40.88dB
25-12-12 12:29:43.063 : --71--> 00001029_012.png | 38.77dB
25-12-12 12:29:44.756 : --72--> 00001031_003.png | 37.95dB
25-12-12 12:29:46.632 : --73--> 00001043_005.png | 38.85dB
25-12-12 12:29:48.325 : --74--> 00001075_013.png | 32.80dB
25-12-12 12:29:50.232 : --75--> 00001075_042.png | 38.94dB
25-12-12 12:29:52.491 : --76--> 00001086_000.png | 39.90dB
25-12-12 12:29:54.148 : --77--> 00001088_000.png | 37.99dB
25-12-12 12:29:55.965 : --78--> 00001093_012.png | 36.73dB
25-12-12 12:29:57.711 : --79--> 00001094_002.png | 36.58dB
25-12-12 12:29:59.430 : --80--> 00001110_001.png | 39.81dB
25-12-12 12:30:01.170 : --81--> 00001148_001.png | 38.46dB
25-12-12 12:30:02.928 : --82--> 00001157_005.png | 35.94dB
25-12-12 12:30:04.544 : --83--> 00001170_009.png | 41.07dB
25-12-12 12:30:06.327 : --84--> 00001170_037.png | 36.78dB
25-12-12 12:30:08.226 : --85--> 00001182_011.png | 39.57dB
25-12-12 12:30:09.877 : --86--> 00001187_000.png | 37.03dB
25-12-12 12:30:11.647 : --87--> 00001192_000.png | 38.85dB
25-12-12 12:30:13.374 : --88--> 00001194_004.png | 38.60dB
25-12-12 12:30:15.048 : --89--> 00001210_000.png | 37.45dB
25-12-12 12:30:16.838 : --90--> 00001236_000.png | 38.34dB
25-12-12 12:30:18.441 : --91--> 00001247_004.png | 40.35dB
25-12-12 12:30:20.117 : --92--> 00001250_010.png | 39.59dB
25-12-12 12:30:21.840 : --93--> 00001268_004.png | 40.79dB
25-12-12 12:30:23.591 : --94--> 00001278_011.png | 32.31dB
25-12-12 12:30:25.267 : --95--> 00001285_003.png | 34.35dB
25-12-12 12:30:26.907 : --96--> 00001294_000.png | 37.47dB
25-12-12 12:30:28.616 : --97--> 00001301_024.png | 33.44dB
25-12-12 12:30:30.316 : --98--> 00001304_006.png | 38.70dB
25-12-12 12:30:32.054 : --99--> 00001324_000.png | 38.94dB
25-12-12 12:30:33.888 : -100--> 00001330_004.png | 36.61dB
25-12-12 12:30:34.296 : <epoch:  4, iter:   4,000, Average PSNR : 37.31dB

25-12-12 12:30:54.851 : <epoch:  4, iter:   4,050, lr:1.000e-04> G_loss: 7.288e-03 
25-12-12 12:31:15.435 : <epoch:  4, iter:   4,100, lr:1.000e-04> G_loss: 1.029e-02 
25-12-12 12:31:36.077 : <epoch:  4, iter:   4,150, lr:1.000e-04> G_loss: 1.128e-02 
25-12-12 12:31:56.736 : <epoch:  4, iter:   4,200, lr:1.000e-04> G_loss: 9.914e-03 
25-12-12 12:32:17.278 : <epoch:  4, iter:   4,250, lr:1.000e-04> G_loss: 6.484e-03 
25-12-12 12:32:37.877 : <epoch:  4, iter:   4,300, lr:1.000e-04> G_loss: 5.427e-03 
25-12-12 12:33:03.400 : <epoch:  5, iter:   4,350, lr:1.000e-04> G_loss: 4.376e-03 
25-12-12 12:33:24.039 : <epoch:  5, iter:   4,400, lr:1.000e-04> G_loss: 8.089e-03 
25-12-12 12:33:44.737 : <epoch:  5, iter:   4,450, lr:1.000e-04> G_loss: 7.472e-03 
25-12-12 12:34:05.453 : <epoch:  5, iter:   4,500, lr:1.000e-04> G_loss: 5.780e-03 
25-12-12 12:34:05.453 : Saving the model.
25-12-12 12:34:09.409 : ---1--> 00000033_000.png | 39.82dB
25-12-12 12:34:11.138 : ---2--> 00000042_006.png | 34.65dB
25-12-12 12:34:12.753 : ---3--> 00000054_004.png | 43.67dB
25-12-12 12:34:14.380 : ---4--> 00000061_007.png | 33.35dB
25-12-12 12:34:15.991 : ---5--> 00000103_005.png | 39.66dB
25-12-12 12:34:17.595 : ---6--> 00000116_021.png | 39.30dB
25-12-12 12:34:19.189 : ---7--> 00000165_006.png | 40.45dB
25-12-12 12:34:21.012 : ---8--> 00000179_006.png | 42.92dB
25-12-12 12:34:22.588 : ---9--> 00000181_050.png | 35.20dB
25-12-12 12:34:24.203 : --10--> 00000211_024.png | 37.68dB
25-12-12 12:34:25.784 : --11--> 00000211_037.png | 40.93dB
25-12-12 12:34:27.367 : --12--> 00000246_017.png | 40.83dB
25-12-12 12:34:28.939 : --13--> 00000248_009.png | 34.96dB
25-12-12 12:34:30.572 : --14--> 00000248_022.png | 39.20dB
25-12-12 12:34:32.165 : --15--> 00000248_026.png | 41.22dB
25-12-12 12:34:33.765 : --16--> 00000255_001.png | 33.34dB
25-12-12 12:34:35.387 : --17--> 00000279_000.png | 39.69dB
25-12-12 12:34:37.005 : --18--> 00000289_007.png | 39.25dB
25-12-12 12:34:38.608 : --19--> 00000331_000.png | 42.47dB
25-12-12 12:34:40.319 : --20--> 00000339_000.png | 38.74dB
25-12-12 12:34:41.914 : --21--> 00000360_005.png | 40.99dB
25-12-12 12:34:43.552 : --22--> 00000381_004.png | 39.95dB
25-12-12 12:34:45.141 : --23--> 00000398_005.png | 39.17dB
25-12-12 12:34:46.804 : --24--> 00000398_007.png | 32.39dB
25-12-12 12:34:48.424 : --25--> 00000402_006.png | 33.88dB
25-12-12 12:34:50.001 : --26--> 00000417_002.png | 39.91dB
25-12-12 12:34:51.582 : --27--> 00000437_000.png | 38.70dB
25-12-12 12:34:53.294 : --28--> 00000440_000.png | 39.33dB
25-12-12 12:34:54.923 : --29--> 00000443_004.png | 33.54dB
25-12-12 12:34:56.503 : --30--> 00000446_000.png | 40.16dB
25-12-12 12:34:58.103 : --31--> 00000459_045.png | 32.32dB
25-12-12 12:34:59.782 : --32--> 00000468_006.png | 34.89dB
25-12-12 12:35:01.358 : --33--> 00000468_037.png | 39.75dB
25-12-12 12:35:02.979 : --34--> 00000468_047.png | 37.57dB
25-12-12 12:35:04.553 : --35--> 00000481_000.png | 39.98dB
25-12-12 12:35:06.132 : --36--> 00000491_009.png | 41.10dB
25-12-12 12:35:07.707 : --37--> 00000491_011.png | 40.13dB
25-12-12 12:35:09.338 : --38--> 00000491_014.png | 37.61dB
25-12-12 12:35:10.953 : --39--> 00000494_007.png | 37.28dB
25-12-12 12:35:12.563 : --40--> 00000500_006.png | 39.29dB
25-12-12 12:35:14.162 : --41--> 00000506_022.png | 35.94dB
25-12-12 12:35:15.765 : --42--> 00000521_000.png | 40.44dB
25-12-12 12:35:17.363 : --43--> 00000526_001.png | 39.80dB
25-12-12 12:35:18.949 : --44--> 00000533_003.png | 38.01dB
25-12-12 12:35:20.535 : --45--> 00000547_007.png | 39.25dB
25-12-12 12:35:22.156 : --46--> 00000556_003.png | 39.37dB
25-12-12 12:35:23.759 : --47--> 00000573_004.png | 33.62dB
25-12-12 12:35:25.503 : --48--> 00000591_008.png | 41.40dB
25-12-12 12:35:27.077 : --49--> 00000613_004.png | 35.04dB
25-12-12 12:35:28.674 : --50--> 00000623_001.png | 39.78dB
25-12-12 12:35:30.251 : --51--> 00000638_000.png | 39.79dB
25-12-12 12:35:31.897 : --52--> 00000659_001.png | 43.18dB
25-12-12 12:35:33.476 : --53--> 00000704_000.png | 40.86dB
25-12-12 12:35:35.124 : --54--> 00000720_000.png | 39.55dB
25-12-12 12:35:36.726 : --55--> 00000731_008.png | 39.58dB
25-12-12 12:35:38.318 : --56--> 00000743_002.png | 34.27dB
25-12-12 12:35:39.898 : --57--> 00000756_004.png | 38.73dB
25-12-12 12:35:41.546 : --58--> 00000766_010.png | 34.32dB
25-12-12 12:35:43.134 : --59--> 00000776_000.png | 37.02dB
25-12-12 12:35:44.804 : --60--> 00000777_000.png | 38.63dB
25-12-12 12:35:46.401 : --61--> 00000791_000.png | 42.53dB
25-12-12 12:35:48.055 : --62--> 00000798_027.png | 33.03dB
25-12-12 12:35:49.681 : --63--> 00000809_004.png | 39.33dB
25-12-12 12:35:51.307 : --64--> 00000827_003.png | 33.17dB
25-12-12 12:35:52.880 : --65--> 00000827_009.png | 35.77dB
25-12-12 12:35:54.493 : --66--> 00000830_002.png | 34.88dB
25-12-12 12:35:56.078 : --67--> 00000830_005.png | 44.03dB
25-12-12 12:35:57.665 : --68--> 00000853_001.png | 41.10dB
25-12-12 12:35:59.245 : --69--> 00000938_006.png | 34.96dB
25-12-12 12:36:00.879 : --70--> 00000949_000.png | 44.54dB
25-12-12 12:36:02.488 : --71--> 00001029_012.png | 40.09dB
25-12-12 12:36:04.159 : --72--> 00001031_003.png | 39.19dB
25-12-12 12:36:05.762 : --73--> 00001043_005.png | 40.21dB
25-12-12 12:36:07.354 : --74--> 00001075_013.png | 33.16dB
25-12-12 12:36:08.971 : --75--> 00001075_042.png | 40.74dB
25-12-12 12:36:10.604 : --76--> 00001086_000.png | 41.98dB
25-12-12 12:36:12.227 : --77--> 00001088_000.png | 39.25dB
25-12-12 12:36:13.829 : --78--> 00001093_012.png | 37.58dB
25-12-12 12:36:15.419 : --79--> 00001094_002.png | 37.42dB
25-12-12 12:36:17.049 : --80--> 00001110_001.png | 42.47dB
25-12-12 12:36:18.638 : --81--> 00001148_001.png | 40.24dB
25-12-12 12:36:20.293 : --82--> 00001157_005.png | 36.87dB
25-12-12 12:36:21.887 : --83--> 00001170_009.png | 45.05dB
25-12-12 12:36:23.478 : --84--> 00001170_037.png | 38.03dB
25-12-12 12:36:25.059 : --85--> 00001182_011.png | 42.02dB
25-12-12 12:36:26.797 : --86--> 00001187_000.png | 38.06dB
25-12-12 12:36:28.403 : --87--> 00001192_000.png | 40.52dB
25-12-12 12:36:30.012 : --88--> 00001194_004.png | 39.59dB
25-12-12 12:36:31.621 : --89--> 00001210_000.png | 37.85dB
25-12-12 12:36:33.212 : --90--> 00001236_000.png | 39.37dB
25-12-12 12:36:34.811 : --91--> 00001247_004.png | 43.50dB
25-12-12 12:36:36.437 : --92--> 00001250_010.png | 42.03dB
25-12-12 12:36:38.029 : --93--> 00001268_004.png | 44.74dB
25-12-12 12:36:39.641 : --94--> 00001278_011.png | 32.62dB
25-12-12 12:36:41.242 : --95--> 00001285_003.png | 34.90dB
25-12-12 12:36:42.966 : --96--> 00001294_000.png | 38.57dB
25-12-12 12:36:44.559 : --97--> 00001301_024.png | 33.85dB
25-12-12 12:36:46.246 : --98--> 00001304_006.png | 39.97dB
25-12-12 12:36:47.831 : --99--> 00001324_000.png | 41.17dB
25-12-12 12:36:49.426 : -100--> 00001330_004.png | 37.50dB
25-12-12 12:36:49.820 : <epoch:  5, iter:   4,500, Average PSNR : 38.66dB

25-12-12 12:37:10.565 : <epoch:  5, iter:   4,550, lr:1.000e-04> G_loss: 8.449e-03 
25-12-12 12:37:31.083 : <epoch:  5, iter:   4,600, lr:1.000e-04> G_loss: 6.946e-03 
25-12-12 12:37:51.584 : <epoch:  5, iter:   4,650, lr:1.000e-04> G_loss: 8.621e-03 
25-12-12 12:38:12.280 : <epoch:  5, iter:   4,700, lr:1.000e-04> G_loss: 7.177e-03 
25-12-12 12:38:33.000 : <epoch:  5, iter:   4,750, lr:1.000e-04> G_loss: 8.196e-03 
25-12-12 12:38:53.481 : <epoch:  5, iter:   4,800, lr:1.000e-04> G_loss: 1.118e-02 
25-12-12 12:39:13.982 : <epoch:  5, iter:   4,850, lr:1.000e-04> G_loss: 6.747e-03 
25-12-12 12:39:34.698 : <epoch:  5, iter:   4,900, lr:1.000e-04> G_loss: 6.729e-03 
25-12-12 12:39:55.533 : <epoch:  5, iter:   4,950, lr:1.000e-04> G_loss: 1.127e-02 
25-12-12 12:40:15.977 : <epoch:  5, iter:   5,000, lr:2.500e-05> G_loss: 8.602e-03 
25-12-12 12:40:15.977 : Saving the model.
25-12-12 12:40:19.897 : ---1--> 00000033_000.png | 39.31dB
25-12-12 12:40:21.494 : ---2--> 00000042_006.png | 34.58dB
25-12-12 12:40:23.045 : ---3--> 00000054_004.png | 39.68dB
25-12-12 12:40:24.649 : ---4--> 00000061_007.png | 33.34dB
25-12-12 12:40:26.244 : ---5--> 00000103_005.png | 39.02dB
25-12-12 12:40:27.803 : ---6--> 00000116_021.png | 38.95dB
25-12-12 12:40:29.352 : ---7--> 00000165_006.png | 39.04dB
25-12-12 12:40:30.906 : ---8--> 00000179_006.png | 42.49dB
25-12-12 12:40:32.466 : ---9--> 00000181_050.png | 35.17dB
25-12-12 12:40:34.051 : --10--> 00000211_024.png | 37.63dB
25-12-12 12:40:35.649 : --11--> 00000211_037.png | 40.83dB
25-12-12 12:40:37.228 : --12--> 00000246_017.png | 40.45dB
25-12-12 12:40:38.805 : --13--> 00000248_009.png | 34.89dB
25-12-12 12:40:40.391 : --14--> 00000248_022.png | 38.72dB
25-12-12 12:40:41.993 : --15--> 00000248_026.png | 39.73dB
25-12-12 12:40:43.591 : --16--> 00000255_001.png | 33.38dB
25-12-12 12:40:45.250 : --17--> 00000279_000.png | 39.18dB
25-12-12 12:40:46.873 : --18--> 00000289_007.png | 38.50dB
25-12-12 12:40:48.486 : --19--> 00000331_000.png | 41.37dB
25-12-12 12:40:50.107 : --20--> 00000339_000.png | 38.35dB
25-12-12 12:40:51.724 : --21--> 00000360_005.png | 39.55dB
25-12-12 12:40:53.361 : --22--> 00000381_004.png | 39.19dB
25-12-12 12:40:54.944 : --23--> 00000398_005.png | 38.53dB
25-12-12 12:40:56.521 : --24--> 00000398_007.png | 32.25dB
25-12-12 12:40:58.121 : --25--> 00000402_006.png | 33.87dB
25-12-12 12:40:59.765 : --26--> 00000417_002.png | 39.42dB
25-12-12 12:41:01.397 : --27--> 00000437_000.png | 38.37dB
25-12-12 12:41:03.010 : --28--> 00000440_000.png | 38.69dB
25-12-12 12:41:04.622 : --29--> 00000443_004.png | 33.54dB
25-12-12 12:41:06.212 : --30--> 00000446_000.png | 39.56dB
25-12-12 12:41:07.810 : --31--> 00000459_045.png | 32.30dB
25-12-12 12:41:09.427 : --32--> 00000468_006.png | 34.86dB
25-12-12 12:41:11.046 : --33--> 00000468_037.png | 39.32dB
25-12-12 12:41:12.642 : --34--> 00000468_047.png | 37.52dB
25-12-12 12:41:14.250 : --35--> 00000481_000.png | 38.49dB
25-12-12 12:41:15.858 : --36--> 00000491_009.png | 41.02dB
25-12-12 12:41:17.442 : --37--> 00000491_011.png | 40.04dB
25-12-12 12:41:19.072 : --38--> 00000491_014.png | 37.77dB
25-12-12 12:41:20.701 : --39--> 00000494_007.png | 37.05dB
25-12-12 12:41:22.307 : --40--> 00000500_006.png | 38.67dB
25-12-12 12:41:23.924 : --41--> 00000506_022.png | 35.94dB
25-12-12 12:41:25.539 : --42--> 00000521_000.png | 39.57dB
25-12-12 12:41:27.149 : --43--> 00000526_001.png | 39.48dB
25-12-12 12:41:28.732 : --44--> 00000533_003.png | 37.74dB
25-12-12 12:41:30.333 : --45--> 00000547_007.png | 38.61dB
25-12-12 12:41:31.953 : --46--> 00000556_003.png | 38.79dB
25-12-12 12:41:33.577 : --47--> 00000573_004.png | 33.51dB
25-12-12 12:41:35.154 : --48--> 00000591_008.png | 40.45dB
25-12-12 12:41:36.757 : --49--> 00000613_004.png | 34.74dB
25-12-12 12:41:38.323 : --50--> 00000623_001.png | 39.44dB
25-12-12 12:41:39.961 : --51--> 00000638_000.png | 39.15dB
25-12-12 12:41:41.531 : --52--> 00000659_001.png | 41.58dB
25-12-12 12:41:43.110 : --53--> 00000704_000.png | 39.63dB
25-12-12 12:41:44.711 : --54--> 00000720_000.png | 39.34dB
25-12-12 12:41:46.296 : --55--> 00000731_008.png | 39.05dB
25-12-12 12:41:47.895 : --56--> 00000743_002.png | 34.13dB
25-12-12 12:41:49.482 : --57--> 00000756_004.png | 38.11dB
25-12-12 12:41:51.082 : --58--> 00000766_010.png | 34.27dB
25-12-12 12:41:52.689 : --59--> 00000776_000.png | 36.41dB
25-12-12 12:41:54.325 : --60--> 00000777_000.png | 37.84dB
25-12-12 12:41:55.932 : --61--> 00000791_000.png | 40.44dB
25-12-12 12:41:57.535 : --62--> 00000798_027.png | 33.01dB
25-12-12 12:41:59.134 : --63--> 00000809_004.png | 38.93dB
25-12-12 12:42:00.736 : --64--> 00000827_003.png | 33.16dB
25-12-12 12:42:02.388 : --65--> 00000827_009.png | 35.79dB
25-12-12 12:42:04.005 : --66--> 00000830_002.png | 34.77dB
25-12-12 12:42:05.613 : --67--> 00000830_005.png | 43.79dB
25-12-12 12:42:07.227 : --68--> 00000853_001.png | 39.76dB
25-12-12 12:42:08.806 : --69--> 00000938_006.png | 34.60dB
25-12-12 12:42:10.437 : --70--> 00000949_000.png | 43.35dB
25-12-12 12:42:12.044 : --71--> 00001029_012.png | 39.65dB
25-12-12 12:42:13.639 : --72--> 00001031_003.png | 38.35dB
25-12-12 12:42:15.219 : --73--> 00001043_005.png | 40.05dB
25-12-12 12:42:16.820 : --74--> 00001075_013.png | 33.20dB
25-12-12 12:42:18.418 : --75--> 00001075_042.png | 39.43dB
25-12-12 12:42:20.012 : --76--> 00001086_000.png | 41.86dB
25-12-12 12:42:21.723 : --77--> 00001088_000.png | 38.54dB
25-12-12 12:42:23.318 : --78--> 00001093_012.png | 37.33dB
25-12-12 12:42:24.920 : --79--> 00001094_002.png | 37.49dB
25-12-12 12:42:26.499 : --80--> 00001110_001.png | 41.54dB
25-12-12 12:42:28.078 : --81--> 00001148_001.png | 39.61dB
25-12-12 12:42:29.718 : --82--> 00001157_005.png | 36.14dB
25-12-12 12:42:31.296 : --83--> 00001170_009.png | 43.55dB
25-12-12 12:42:32.893 : --84--> 00001170_037.png | 37.48dB
25-12-12 12:42:34.502 : --85--> 00001182_011.png | 40.12dB
25-12-12 12:42:36.097 : --86--> 00001187_000.png | 37.95dB
25-12-12 12:42:37.687 : --87--> 00001192_000.png | 39.73dB
25-12-12 12:42:39.275 : --88--> 00001194_004.png | 39.34dB
25-12-12 12:42:40.876 : --89--> 00001210_000.png | 37.72dB
25-12-12 12:42:42.496 : --90--> 00001236_000.png | 39.03dB
25-12-12 12:42:44.109 : --91--> 00001247_004.png | 42.29dB
25-12-12 12:42:45.712 : --92--> 00001250_010.png | 41.84dB
25-12-12 12:42:47.311 : --93--> 00001268_004.png | 43.25dB
25-12-12 12:42:48.918 : --94--> 00001278_011.png | 32.62dB
25-12-12 12:42:50.511 : --95--> 00001285_003.png | 34.92dB
25-12-12 12:42:52.116 : --96--> 00001294_000.png | 38.07dB
25-12-12 12:42:53.718 : --97--> 00001301_024.png | 33.81dB
25-12-12 12:42:55.339 : --98--> 00001304_006.png | 39.42dB
25-12-12 12:42:56.939 : --99--> 00001324_000.png | 39.92dB
25-12-12 12:42:58.523 : -100--> 00001330_004.png | 37.35dB
25-12-12 12:42:58.881 : <epoch:  5, iter:   5,000, Average PSNR : 38.12dB

25-12-12 12:43:19.578 : <epoch:  5, iter:   5,050, lr:5.000e-05> G_loss: 5.638e-03 
25-12-12 12:43:44.985 : <epoch:  6, iter:   5,100, lr:5.000e-05> G_loss: 5.740e-03 
25-12-12 12:44:05.663 : <epoch:  6, iter:   5,150, lr:5.000e-05> G_loss: 6.740e-03 
25-12-12 12:44:26.858 : <epoch:  6, iter:   5,200, lr:5.000e-05> G_loss: 7.278e-03 
25-12-12 12:44:47.286 : <epoch:  6, iter:   5,250, lr:5.000e-05> G_loss: 7.304e-03 
25-12-12 12:45:07.707 : <epoch:  6, iter:   5,300, lr:5.000e-05> G_loss: 6.881e-03 
25-12-12 12:45:28.309 : <epoch:  6, iter:   5,350, lr:5.000e-05> G_loss: 6.265e-03 
25-12-12 12:45:49.053 : <epoch:  6, iter:   5,400, lr:5.000e-05> G_loss: 6.950e-03 
25-12-12 12:46:09.630 : <epoch:  6, iter:   5,450, lr:5.000e-05> G_loss: 3.928e-03 
25-12-12 12:46:30.176 : <epoch:  6, iter:   5,500, lr:5.000e-05> G_loss: 4.648e-03 
25-12-12 12:46:30.176 : Saving the model.
25-12-12 12:46:34.197 : ---1--> 00000033_000.png | 39.79dB
25-12-12 12:46:36.023 : ---2--> 00000042_006.png | 34.73dB
25-12-12 12:46:37.823 : ---3--> 00000054_004.png | 43.51dB
25-12-12 12:46:39.519 : ---4--> 00000061_007.png | 33.38dB
25-12-12 12:46:41.212 : ---5--> 00000103_005.png | 39.62dB
25-12-12 12:46:43.056 : ---6--> 00000116_021.png | 39.22dB
25-12-12 12:46:44.873 : ---7--> 00000165_006.png | 40.93dB
25-12-12 12:46:46.587 : ---8--> 00000179_006.png | 42.84dB
25-12-12 12:46:48.347 : ---9--> 00000181_050.png | 35.22dB
25-12-12 12:46:50.199 : --10--> 00000211_024.png | 37.73dB
25-12-12 12:46:52.008 : --11--> 00000211_037.png | 40.90dB
25-12-12 12:46:53.735 : --12--> 00000246_017.png | 41.15dB
25-12-12 12:46:55.527 : --13--> 00000248_009.png | 34.93dB
25-12-12 12:46:57.204 : --14--> 00000248_022.png | 39.22dB
25-12-12 12:46:58.963 : --15--> 00000248_026.png | 41.17dB
25-12-12 12:47:00.665 : --16--> 00000255_001.png | 33.41dB
25-12-12 12:47:02.475 : --17--> 00000279_000.png | 39.65dB
25-12-12 12:47:04.288 : --18--> 00000289_007.png | 39.29dB
25-12-12 12:47:06.033 : --19--> 00000331_000.png | 42.25dB
25-12-12 12:47:08.258 : --20--> 00000339_000.png | 38.77dB
25-12-12 12:47:10.196 : --21--> 00000360_005.png | 40.92dB
25-12-12 12:47:12.394 : --22--> 00000381_004.png | 39.92dB
25-12-12 12:47:14.233 : --23--> 00000398_005.png | 39.12dB
25-12-12 12:47:16.088 : --24--> 00000398_007.png | 32.41dB
25-12-12 12:47:17.934 : --25--> 00000402_006.png | 33.91dB
25-12-12 12:47:20.241 : --26--> 00000417_002.png | 39.95dB
25-12-12 12:47:22.128 : --27--> 00000437_000.png | 38.69dB
25-12-12 12:47:23.978 : --28--> 00000440_000.png | 39.33dB
25-12-12 12:47:25.736 : --29--> 00000443_004.png | 33.55dB
25-12-12 12:47:27.954 : --30--> 00000446_000.png | 40.13dB
25-12-12 12:47:29.807 : --31--> 00000459_045.png | 32.29dB
25-12-12 12:47:31.669 : --32--> 00000468_006.png | 34.98dB
25-12-12 12:47:33.477 : --33--> 00000468_037.png | 39.76dB
25-12-12 12:47:35.653 : --34--> 00000468_047.png | 37.57dB
25-12-12 12:47:37.844 : --35--> 00000481_000.png | 39.30dB
25-12-12 12:47:40.135 : --36--> 00000491_009.png | 41.05dB
25-12-12 12:47:41.991 : --37--> 00000491_011.png | 40.16dB
25-12-12 12:47:44.274 : --38--> 00000491_014.png | 37.68dB
25-12-12 12:47:45.913 : --39--> 00000494_007.png | 37.32dB
25-12-12 12:47:48.134 : --40--> 00000500_006.png | 39.28dB
25-12-12 12:47:49.944 : --41--> 00000506_022.png | 35.99dB
25-12-12 12:47:51.763 : --42--> 00000521_000.png | 40.36dB
25-12-12 12:47:53.835 : --43--> 00000526_001.png | 39.83dB
25-12-12 12:47:55.574 : --44--> 00000533_003.png | 37.96dB
25-12-12 12:47:57.234 : --45--> 00000547_007.png | 39.23dB
25-12-12 12:47:59.078 : --46--> 00000556_003.png | 39.37dB
25-12-12 12:48:00.907 : --47--> 00000573_004.png | 33.68dB
25-12-12 12:48:02.632 : --48--> 00000591_008.png | 41.35dB
25-12-12 12:48:04.445 : --49--> 00000613_004.png | 34.90dB
25-12-12 12:48:06.181 : --50--> 00000623_001.png | 39.81dB
25-12-12 12:48:07.840 : --51--> 00000638_000.png | 39.79dB
25-12-12 12:48:09.767 : --52--> 00000659_001.png | 42.92dB
25-12-12 12:48:11.441 : --53--> 00000704_000.png | 40.80dB
25-12-12 12:48:13.242 : --54--> 00000720_000.png | 39.76dB
25-12-12 12:48:15.103 : --55--> 00000731_008.png | 39.59dB
25-12-12 12:48:16.964 : --56--> 00000743_002.png | 34.32dB
25-12-12 12:48:18.857 : --57--> 00000756_004.png | 38.45dB
25-12-12 12:48:20.758 : --58--> 00000766_010.png | 34.33dB
25-12-12 12:48:22.499 : --59--> 00000776_000.png | 36.67dB
25-12-12 12:48:24.329 : --60--> 00000777_000.png | 38.40dB
25-12-12 12:48:26.194 : --61--> 00000791_000.png | 42.41dB
25-12-12 12:48:28.385 : --62--> 00000798_027.png | 33.03dB
25-12-12 12:48:30.109 : --63--> 00000809_004.png | 39.38dB
25-12-12 12:48:32.334 : --64--> 00000827_003.png | 33.18dB
25-12-12 12:48:33.958 : --65--> 00000827_009.png | 35.82dB
25-12-12 12:48:35.754 : --66--> 00000830_002.png | 35.03dB
25-12-12 12:48:37.478 : --67--> 00000830_005.png | 43.72dB
25-12-12 12:48:39.416 : --68--> 00000853_001.png | 40.94dB
25-12-12 12:48:41.364 : --69--> 00000938_006.png | 34.79dB
25-12-12 12:48:43.610 : --70--> 00000949_000.png | 44.24dB
25-12-12 12:48:45.277 : --71--> 00001029_012.png | 40.15dB
25-12-12 12:48:47.005 : --72--> 00001031_003.png | 39.18dB
25-12-12 12:48:48.719 : --73--> 00001043_005.png | 40.28dB
25-12-12 12:48:50.447 : --74--> 00001075_013.png | 33.20dB
25-12-12 12:48:52.162 : --75--> 00001075_042.png | 40.91dB
25-12-12 12:48:53.993 : --76--> 00001086_000.png | 41.88dB
25-12-12 12:48:55.724 : --77--> 00001088_000.png | 39.21dB
25-12-12 12:48:57.636 : --78--> 00001093_012.png | 37.62dB
25-12-12 12:48:59.335 : --79--> 00001094_002.png | 37.44dB
25-12-12 12:49:01.058 : --80--> 00001110_001.png | 42.31dB
25-12-12 12:49:02.712 : --81--> 00001148_001.png | 40.12dB
25-12-12 12:49:04.420 : --82--> 00001157_005.png | 36.62dB
25-12-12 12:49:06.099 : --83--> 00001170_009.png | 44.70dB
25-12-12 12:49:07.810 : --84--> 00001170_037.png | 37.95dB
25-12-12 12:49:09.505 : --85--> 00001182_011.png | 41.89dB
25-12-12 12:49:11.287 : --86--> 00001187_000.png | 38.19dB
25-12-12 12:49:12.966 : --87--> 00001192_000.png | 40.50dB
25-12-12 12:49:14.699 : --88--> 00001194_004.png | 39.58dB
25-12-12 12:49:16.537 : --89--> 00001210_000.png | 38.31dB
25-12-12 12:49:18.397 : --90--> 00001236_000.png | 39.39dB
25-12-12 12:49:20.274 : --91--> 00001247_004.png | 43.31dB
25-12-12 12:49:21.955 : --92--> 00001250_010.png | 41.92dB
25-12-12 12:49:24.148 : --93--> 00001268_004.png | 44.38dB
25-12-12 12:49:25.837 : --94--> 00001278_011.png | 32.64dB
25-12-12 12:49:27.705 : --95--> 00001285_003.png | 34.94dB
25-12-12 12:49:29.472 : --96--> 00001294_000.png | 38.60dB
25-12-12 12:49:31.242 : --97--> 00001301_024.png | 33.83dB
25-12-12 12:49:32.987 : --98--> 00001304_006.png | 39.95dB
25-12-12 12:49:34.871 : --99--> 00001324_000.png | 41.06dB
25-12-12 12:49:36.801 : -100--> 00001330_004.png | 37.60dB
25-12-12 12:49:37.161 : <epoch:  6, iter:   5,500, Average PSNR : 38.63dB

25-12-12 12:49:57.767 : <epoch:  6, iter:   5,550, lr:5.000e-05> G_loss: 6.471e-03 
25-12-12 12:50:18.497 : <epoch:  6, iter:   5,600, lr:5.000e-05> G_loss: 5.991e-03 
25-12-12 12:50:39.162 : <epoch:  6, iter:   5,650, lr:5.000e-05> G_loss: 6.885e-03 
25-12-12 12:50:59.646 : <epoch:  6, iter:   5,700, lr:5.000e-05> G_loss: 9.200e-03 
25-12-12 12:51:20.203 : <epoch:  6, iter:   5,750, lr:5.000e-05> G_loss: 6.339e-03 
25-12-12 12:51:41.032 : <epoch:  6, iter:   5,800, lr:5.000e-05> G_loss: 5.585e-03 
25-12-12 12:52:01.620 : <epoch:  6, iter:   5,850, lr:5.000e-05> G_loss: 7.194e-03 
25-12-12 12:52:27.089 : <epoch:  7, iter:   5,900, lr:5.000e-05> G_loss: 5.723e-03 
25-12-12 12:52:48.146 : <epoch:  7, iter:   5,950, lr:5.000e-05> G_loss: 5.035e-03 
25-12-12 12:53:08.865 : <epoch:  7, iter:   6,000, lr:5.000e-05> G_loss: 5.298e-03 
25-12-12 12:53:08.865 : Saving the model.
25-12-12 12:53:12.817 : ---1--> 00000033_000.png | 39.85dB
25-12-12 12:53:14.442 : ---2--> 00000042_006.png | 34.74dB
25-12-12 12:53:15.999 : ---3--> 00000054_004.png | 43.92dB
25-12-12 12:53:17.586 : ---4--> 00000061_007.png | 33.37dB
25-12-12 12:53:19.143 : ---5--> 00000103_005.png | 39.71dB
25-12-12 12:53:20.794 : ---6--> 00000116_021.png | 39.44dB
25-12-12 12:53:22.358 : ---7--> 00000165_006.png | 41.14dB
25-12-12 12:53:23.932 : ---8--> 00000179_006.png | 43.02dB
25-12-12 12:53:25.543 : ---9--> 00000181_050.png | 35.25dB
25-12-12 12:53:27.142 : --10--> 00000211_024.png | 37.74dB
25-12-12 12:53:28.761 : --11--> 00000211_037.png | 40.97dB
25-12-12 12:53:30.392 : --12--> 00000246_017.png | 41.32dB
25-12-12 12:53:31.973 : --13--> 00000248_009.png | 34.98dB
25-12-12 12:53:33.547 : --14--> 00000248_022.png | 39.28dB
25-12-12 12:53:35.131 : --15--> 00000248_026.png | 41.34dB
25-12-12 12:53:36.710 : --16--> 00000255_001.png | 33.44dB
25-12-12 12:53:38.271 : --17--> 00000279_000.png | 39.69dB
25-12-12 12:53:39.893 : --18--> 00000289_007.png | 39.35dB
25-12-12 12:53:41.474 : --19--> 00000331_000.png | 42.64dB
25-12-12 12:53:43.068 : --20--> 00000339_000.png | 38.77dB
25-12-12 12:53:44.668 : --21--> 00000360_005.png | 41.09dB
25-12-12 12:53:46.267 : --22--> 00000381_004.png | 39.99dB
25-12-12 12:53:47.873 : --23--> 00000398_005.png | 39.21dB
25-12-12 12:53:49.446 : --24--> 00000398_007.png | 32.54dB
25-12-12 12:53:51.057 : --25--> 00000402_006.png | 33.92dB
25-12-12 12:53:52.635 : --26--> 00000417_002.png | 40.03dB
25-12-12 12:53:54.250 : --27--> 00000437_000.png | 38.75dB
25-12-12 12:53:55.838 : --28--> 00000440_000.png | 39.41dB
25-12-12 12:53:57.462 : --29--> 00000443_004.png | 33.55dB
25-12-12 12:53:59.064 : --30--> 00000446_000.png | 40.23dB
25-12-12 12:54:00.660 : --31--> 00000459_045.png | 32.31dB
25-12-12 12:54:02.262 : --32--> 00000468_006.png | 35.04dB
25-12-12 12:54:03.906 : --33--> 00000468_037.png | 39.81dB
25-12-12 12:54:05.615 : --34--> 00000468_047.png | 37.69dB
25-12-12 12:54:07.228 : --35--> 00000481_000.png | 40.18dB
25-12-12 12:54:08.795 : --36--> 00000491_009.png | 41.17dB
25-12-12 12:54:10.424 : --37--> 00000491_011.png | 40.16dB
25-12-12 12:54:12.050 : --38--> 00000491_014.png | 37.69dB
25-12-12 12:54:13.663 : --39--> 00000494_007.png | 37.35dB
25-12-12 12:54:15.282 : --40--> 00000500_006.png | 39.37dB
25-12-12 12:54:16.868 : --41--> 00000506_022.png | 36.02dB
25-12-12 12:54:18.489 : --42--> 00000521_000.png | 40.61dB
25-12-12 12:54:20.077 : --43--> 00000526_001.png | 39.84dB
25-12-12 12:54:21.663 : --44--> 00000533_003.png | 38.00dB
25-12-12 12:54:23.277 : --45--> 00000547_007.png | 39.31dB
25-12-12 12:54:24.890 : --46--> 00000556_003.png | 39.50dB
25-12-12 12:54:26.482 : --47--> 00000573_004.png | 33.75dB
25-12-12 12:54:28.088 : --48--> 00000591_008.png | 41.45dB
25-12-12 12:54:29.753 : --49--> 00000613_004.png | 34.95dB
25-12-12 12:54:31.376 : --50--> 00000623_001.png | 39.82dB
25-12-12 12:54:32.946 : --51--> 00000638_000.png | 39.85dB
25-12-12 12:54:34.570 : --52--> 00000659_001.png | 43.35dB
25-12-12 12:54:36.144 : --53--> 00000704_000.png | 40.95dB
25-12-12 12:54:37.754 : --54--> 00000720_000.png | 39.98dB
25-12-12 12:54:39.382 : --55--> 00000731_008.png | 39.69dB
25-12-12 12:54:40.979 : --56--> 00000743_002.png | 34.40dB
25-12-12 12:54:42.583 : --57--> 00000756_004.png | 38.82dB
25-12-12 12:54:44.202 : --58--> 00000766_010.png | 34.35dB
25-12-12 12:54:45.781 : --59--> 00000776_000.png | 36.53dB
25-12-12 12:54:47.376 : --60--> 00000777_000.png | 38.87dB
25-12-12 12:54:48.956 : --61--> 00000791_000.png | 42.72dB
25-12-12 12:54:50.584 : --62--> 00000798_027.png | 33.06dB
25-12-12 12:54:52.190 : --63--> 00000809_004.png | 39.48dB
25-12-12 12:54:53.784 : --64--> 00000827_003.png | 33.19dB
25-12-12 12:54:55.461 : --65--> 00000827_009.png | 35.85dB
25-12-12 12:54:57.111 : --66--> 00000830_002.png | 35.10dB
25-12-12 12:54:58.697 : --67--> 00000830_005.png | 44.14dB
25-12-12 12:55:00.294 : --68--> 00000853_001.png | 41.22dB
25-12-12 12:55:01.899 : --69--> 00000938_006.png | 34.79dB
25-12-12 12:55:03.559 : --70--> 00000949_000.png | 44.77dB
25-12-12 12:55:05.156 : --71--> 00001029_012.png | 40.19dB
25-12-12 12:55:06.789 : --72--> 00001031_003.png | 39.21dB
25-12-12 12:55:08.416 : --73--> 00001043_005.png | 40.33dB
25-12-12 12:55:10.038 : --74--> 00001075_013.png | 33.23dB
25-12-12 12:55:11.654 : --75--> 00001075_042.png | 40.95dB
25-12-12 12:55:13.257 : --76--> 00001086_000.png | 42.02dB
25-12-12 12:55:14.852 : --77--> 00001088_000.png | 39.31dB
25-12-12 12:55:16.453 : --78--> 00001093_012.png | 37.67dB
25-12-12 12:55:18.040 : --79--> 00001094_002.png | 37.53dB
25-12-12 12:55:19.629 : --80--> 00001110_001.png | 42.54dB
25-12-12 12:55:21.222 : --81--> 00001148_001.png | 40.37dB
25-12-12 12:55:22.781 : --82--> 00001157_005.png | 36.96dB
25-12-12 12:55:24.380 : --83--> 00001170_009.png | 45.32dB
25-12-12 12:55:25.988 : --84--> 00001170_037.png | 38.14dB
25-12-12 12:55:27.541 : --85--> 00001182_011.png | 42.21dB
25-12-12 12:55:29.091 : --86--> 00001187_000.png | 38.19dB
25-12-12 12:55:30.664 : --87--> 00001192_000.png | 40.61dB
25-12-12 12:55:32.236 : --88--> 00001194_004.png | 39.61dB
25-12-12 12:55:33.806 : --89--> 00001210_000.png | 38.46dB
25-12-12 12:55:35.366 : --90--> 00001236_000.png | 39.40dB
25-12-12 12:55:36.993 : --91--> 00001247_004.png | 43.80dB
25-12-12 12:55:38.649 : --92--> 00001250_010.png | 42.17dB
25-12-12 12:55:40.252 : --93--> 00001268_004.png | 45.04dB
25-12-12 12:55:41.818 : --94--> 00001278_011.png | 32.66dB
25-12-12 12:55:43.378 : --95--> 00001285_003.png | 34.97dB
25-12-12 12:55:44.950 : --96--> 00001294_000.png | 38.62dB
25-12-12 12:55:46.539 : --97--> 00001301_024.png | 33.88dB
25-12-12 12:55:48.143 : --98--> 00001304_006.png | 40.00dB
25-12-12 12:55:49.752 : --99--> 00001324_000.png | 41.34dB
25-12-12 12:55:51.370 : -100--> 00001330_004.png | 37.67dB
25-12-12 12:55:51.728 : <epoch:  7, iter:   6,000, Average PSNR : 38.76dB

25-12-12 12:56:12.443 : <epoch:  7, iter:   6,050, lr:5.000e-05> G_loss: 5.290e-03 
25-12-12 12:56:33.156 : <epoch:  7, iter:   6,100, lr:5.000e-05> G_loss: 1.083e-02 
25-12-12 12:56:53.636 : <epoch:  7, iter:   6,150, lr:5.000e-05> G_loss: 7.581e-03 
25-12-12 12:57:14.229 : <epoch:  7, iter:   6,200, lr:5.000e-05> G_loss: 7.036e-03 
25-12-12 12:57:34.985 : <epoch:  7, iter:   6,250, lr:5.000e-05> G_loss: 5.100e-03 
25-12-12 12:57:55.581 : <epoch:  7, iter:   6,300, lr:5.000e-05> G_loss: 1.004e-02 
25-12-12 12:58:16.141 : <epoch:  7, iter:   6,350, lr:5.000e-05> G_loss: 4.132e-03 
25-12-12 12:58:36.550 : <epoch:  7, iter:   6,400, lr:5.000e-05> G_loss: 5.944e-03 
25-12-12 12:58:57.305 : <epoch:  7, iter:   6,450, lr:5.000e-05> G_loss: 5.803e-03 
25-12-12 12:59:17.917 : <epoch:  7, iter:   6,500, lr:5.000e-05> G_loss: 7.638e-03 
25-12-12 12:59:17.918 : Saving the model.
25-12-12 12:59:21.933 : ---1--> 00000033_000.png | 39.82dB
25-12-12 12:59:23.520 : ---2--> 00000042_006.png | 34.80dB
25-12-12 12:59:25.089 : ---3--> 00000054_004.png | 43.76dB
25-12-12 12:59:26.646 : ---4--> 00000061_007.png | 33.40dB
25-12-12 12:59:28.196 : ---5--> 00000103_005.png | 39.69dB
25-12-12 12:59:29.761 : ---6--> 00000116_021.png | 39.38dB
25-12-12 12:59:31.314 : ---7--> 00000165_006.png | 40.41dB
25-12-12 12:59:32.871 : ---8--> 00000179_006.png | 43.02dB
25-12-12 12:59:34.423 : ---9--> 00000181_050.png | 35.32dB
25-12-12 12:59:35.979 : --10--> 00000211_024.png | 37.79dB
25-12-12 12:59:37.533 : --11--> 00000211_037.png | 40.96dB
25-12-12 12:59:39.139 : --12--> 00000246_017.png | 41.16dB
25-12-12 12:59:40.727 : --13--> 00000248_009.png | 35.01dB
25-12-12 12:59:42.330 : --14--> 00000248_022.png | 39.25dB
25-12-12 12:59:43.924 : --15--> 00000248_026.png | 41.30dB
25-12-12 12:59:45.505 : --16--> 00000255_001.png | 33.46dB
25-12-12 12:59:47.103 : --17--> 00000279_000.png | 39.72dB
25-12-12 12:59:48.705 : --18--> 00000289_007.png | 39.37dB
25-12-12 12:59:50.299 : --19--> 00000331_000.png | 42.57dB
25-12-12 12:59:52.024 : --20--> 00000339_000.png | 38.79dB
25-12-12 12:59:53.622 : --21--> 00000360_005.png | 41.04dB
25-12-12 12:59:55.218 : --22--> 00000381_004.png | 39.94dB
25-12-12 12:59:56.800 : --23--> 00000398_005.png | 39.18dB
25-12-12 12:59:58.372 : --24--> 00000398_007.png | 32.50dB
25-12-12 12:59:59.957 : --25--> 00000402_006.png | 33.92dB
25-12-12 13:00:01.533 : --26--> 00000417_002.png | 40.07dB
25-12-12 13:00:03.114 : --27--> 00000437_000.png | 38.79dB
25-12-12 13:00:04.695 : --28--> 00000440_000.png | 39.46dB
25-12-12 13:00:06.285 : --29--> 00000443_004.png | 33.57dB
25-12-12 13:00:07.851 : --30--> 00000446_000.png | 40.22dB
25-12-12 13:00:09.449 : --31--> 00000459_045.png | 32.38dB
25-12-12 13:00:11.026 : --32--> 00000468_006.png | 35.00dB
25-12-12 13:00:12.606 : --33--> 00000468_037.png | 39.75dB
25-12-12 13:00:14.203 : --34--> 00000468_047.png | 37.71dB
25-12-12 13:00:15.786 : --35--> 00000481_000.png | 39.51dB
25-12-12 13:00:17.363 : --36--> 00000491_009.png | 41.06dB
25-12-12 13:00:18.941 : --37--> 00000491_011.png | 40.17dB
25-12-12 13:00:20.528 : --38--> 00000491_014.png | 37.80dB
25-12-12 13:00:22.103 : --39--> 00000494_007.png | 37.41dB
25-12-12 13:00:23.681 : --40--> 00000500_006.png | 39.40dB
25-12-12 13:00:25.252 : --41--> 00000506_022.png | 36.06dB
25-12-12 13:00:26.843 : --42--> 00000521_000.png | 40.57dB
25-12-12 13:00:28.420 : --43--> 00000526_001.png | 39.85dB
25-12-12 13:00:30.021 : --44--> 00000533_003.png | 38.03dB
25-12-12 13:00:31.604 : --45--> 00000547_007.png | 39.32dB
25-12-12 13:00:33.184 : --46--> 00000556_003.png | 39.51dB
25-12-12 13:00:34.772 : --47--> 00000573_004.png | 33.75dB
25-12-12 13:00:36.383 : --48--> 00000591_008.png | 41.37dB
25-12-12 13:00:37.970 : --49--> 00000613_004.png | 35.20dB
25-12-12 13:00:39.571 : --50--> 00000623_001.png | 39.84dB
25-12-12 13:00:41.171 : --51--> 00000638_000.png | 39.88dB
25-12-12 13:00:42.757 : --52--> 00000659_001.png | 43.25dB
25-12-12 13:00:44.350 : --53--> 00000704_000.png | 40.90dB
25-12-12 13:00:45.931 : --54--> 00000720_000.png | 40.00dB
25-12-12 13:00:47.514 : --55--> 00000731_008.png | 39.65dB
25-12-12 13:00:49.096 : --56--> 00000743_002.png | 34.35dB
25-12-12 13:00:50.681 : --57--> 00000756_004.png | 38.39dB
25-12-12 13:00:52.271 : --58--> 00000766_010.png | 34.35dB
25-12-12 13:00:53.855 : --59--> 00000776_000.png | 36.84dB
25-12-12 13:00:55.435 : --60--> 00000777_000.png | 38.22dB
25-12-12 13:00:57.035 : --61--> 00000791_000.png | 42.64dB
25-12-12 13:00:58.609 : --62--> 00000798_027.png | 33.04dB
25-12-12 13:01:00.199 : --63--> 00000809_004.png | 39.46dB
25-12-12 13:01:01.768 : --64--> 00000827_003.png | 33.17dB
25-12-12 13:01:03.348 : --65--> 00000827_009.png | 35.91dB
25-12-12 13:01:04.925 : --66--> 00000830_002.png | 35.09dB
25-12-12 13:01:06.495 : --67--> 00000830_005.png | 43.97dB
25-12-12 13:01:08.084 : --68--> 00000853_001.png | 41.10dB
25-12-12 13:01:09.692 : --69--> 00000938_006.png | 35.03dB
25-12-12 13:01:11.279 : --70--> 00000949_000.png | 44.68dB
25-12-12 13:01:12.880 : --71--> 00001029_012.png | 40.22dB
25-12-12 13:01:14.483 : --72--> 00001031_003.png | 39.25dB
25-12-12 13:01:16.076 : --73--> 00001043_005.png | 40.35dB
25-12-12 13:01:17.675 : --74--> 00001075_013.png | 33.29dB
25-12-12 13:01:19.285 : --75--> 00001075_042.png | 41.20dB
25-12-12 13:01:20.842 : --76--> 00001086_000.png | 42.01dB
25-12-12 13:01:22.408 : --77--> 00001088_000.png | 39.31dB
25-12-12 13:01:24.014 : --78--> 00001093_012.png | 37.75dB
25-12-12 13:01:25.604 : --79--> 00001094_002.png | 37.45dB
25-12-12 13:01:27.184 : --80--> 00001110_001.png | 42.59dB
25-12-12 13:01:28.766 : --81--> 00001148_001.png | 40.30dB
25-12-12 13:01:30.351 : --82--> 00001157_005.png | 36.69dB
25-12-12 13:01:31.939 : --83--> 00001170_009.png | 45.24dB
25-12-12 13:01:33.524 : --84--> 00001170_037.png | 38.05dB
25-12-12 13:01:35.102 : --85--> 00001182_011.png | 42.09dB
25-12-12 13:01:36.663 : --86--> 00001187_000.png | 38.49dB
25-12-12 13:01:38.247 : --87--> 00001192_000.png | 40.63dB
25-12-12 13:01:39.851 : --88--> 00001194_004.png | 39.61dB
25-12-12 13:01:41.450 : --89--> 00001210_000.png | 37.99dB
25-12-12 13:01:43.033 : --90--> 00001236_000.png | 39.42dB
25-12-12 13:01:44.630 : --91--> 00001247_004.png | 43.65dB
25-12-12 13:01:46.232 : --92--> 00001250_010.png | 42.14dB
25-12-12 13:01:47.835 : --93--> 00001268_004.png | 44.88dB
25-12-12 13:01:49.411 : --94--> 00001278_011.png | 32.68dB
25-12-12 13:01:50.997 : --95--> 00001285_003.png | 34.99dB
25-12-12 13:01:52.583 : --96--> 00001294_000.png | 38.74dB
25-12-12 13:01:54.153 : --97--> 00001301_024.png | 33.91dB
25-12-12 13:01:55.724 : --98--> 00001304_006.png | 40.05dB
25-12-12 13:01:57.300 : --99--> 00001324_000.png | 41.22dB
25-12-12 13:01:58.859 : -100--> 00001330_004.png | 37.66dB
25-12-12 13:01:59.225 : <epoch:  7, iter:   6,500, Average PSNR : 38.73dB

25-12-12 13:02:19.960 : <epoch:  7, iter:   6,550, lr:5.000e-05> G_loss: 5.371e-03 
25-12-12 13:02:40.519 : <epoch:  7, iter:   6,600, lr:5.000e-05> G_loss: 5.777e-03 
25-12-12 13:03:05.814 : <epoch:  8, iter:   6,650, lr:5.000e-05> G_loss: 6.084e-03 
25-12-12 13:03:26.733 : <epoch:  8, iter:   6,700, lr:5.000e-05> G_loss: 5.987e-03 
25-12-12 13:03:47.554 : <epoch:  8, iter:   6,750, lr:5.000e-05> G_loss: 5.179e-03 
25-12-12 13:04:08.112 : <epoch:  8, iter:   6,800, lr:5.000e-05> G_loss: 8.779e-03 
25-12-12 13:04:28.578 : <epoch:  8, iter:   6,850, lr:5.000e-05> G_loss: 7.233e-03 
25-12-12 13:04:49.187 : <epoch:  8, iter:   6,900, lr:5.000e-05> G_loss: 5.911e-03 
25-12-12 13:05:09.852 : <epoch:  8, iter:   6,950, lr:5.000e-05> G_loss: 6.822e-03 
25-12-12 13:05:30.555 : <epoch:  8, iter:   7,000, lr:5.000e-05> G_loss: 7.236e-03 
25-12-12 13:05:30.555 : Saving the model.
25-12-12 13:05:34.563 : ---1--> 00000033_000.png | 39.96dB
25-12-12 13:05:36.407 : ---2--> 00000042_006.png | 34.83dB
25-12-12 13:05:38.097 : ---3--> 00000054_004.png | 44.34dB
25-12-12 13:05:39.946 : ---4--> 00000061_007.png | 33.41dB
25-12-12 13:05:41.624 : ---5--> 00000103_005.png | 39.82dB
25-12-12 13:05:43.374 : ---6--> 00000116_021.png | 39.58dB
25-12-12 13:05:44.985 : ---7--> 00000165_006.png | 40.65dB
25-12-12 13:05:47.201 : ---8--> 00000179_006.png | 43.23dB
25-12-12 13:05:49.123 : ---9--> 00000181_050.png | 35.35dB
25-12-12 13:05:51.059 : --10--> 00000211_024.png | 37.87dB
25-12-12 13:05:52.905 : --11--> 00000211_037.png | 41.07dB
25-12-12 13:05:54.593 : --12--> 00000246_017.png | 41.37dB
25-12-12 13:05:56.312 : --13--> 00000248_009.png | 35.04dB
25-12-12 13:05:58.164 : --14--> 00000248_022.png | 39.40dB
25-12-12 13:05:59.860 : --15--> 00000248_026.png | 41.52dB
25-12-12 13:06:01.600 : --16--> 00000255_001.png | 33.52dB
25-12-12 13:06:03.376 : --17--> 00000279_000.png | 39.84dB
25-12-12 13:06:05.005 : --18--> 00000289_007.png | 39.47dB
25-12-12 13:06:06.648 : --19--> 00000331_000.png | 42.77dB
25-12-12 13:06:08.506 : --20--> 00000339_000.png | 38.91dB
25-12-12 13:06:10.367 : --21--> 00000360_005.png | 41.22dB
25-12-12 13:06:12.031 : --22--> 00000381_004.png | 40.10dB
25-12-12 13:06:13.689 : --23--> 00000398_005.png | 39.28dB
25-12-12 13:06:15.502 : --24--> 00000398_007.png | 32.54dB
25-12-12 13:06:17.203 : --25--> 00000402_006.png | 33.98dB
25-12-12 13:06:19.101 : --26--> 00000417_002.png | 40.18dB
25-12-12 13:06:20.983 : --27--> 00000437_000.png | 38.86dB
25-12-12 13:06:22.833 : --28--> 00000440_000.png | 39.55dB
25-12-12 13:06:24.555 : --29--> 00000443_004.png | 33.59dB
25-12-12 13:06:26.294 : --30--> 00000446_000.png | 40.35dB
25-12-12 13:06:27.902 : --31--> 00000459_045.png | 32.44dB
25-12-12 13:06:29.732 : --32--> 00000468_006.png | 35.05dB
25-12-12 13:06:31.427 : --33--> 00000468_037.png | 39.92dB
25-12-12 13:06:33.648 : --34--> 00000468_047.png | 37.88dB
25-12-12 13:06:35.626 : --35--> 00000481_000.png | 40.00dB
25-12-12 13:06:37.877 : --36--> 00000491_009.png | 41.24dB
25-12-12 13:06:39.660 : --37--> 00000491_011.png | 40.28dB
25-12-12 13:06:41.464 : --38--> 00000491_014.png | 37.70dB
25-12-12 13:06:43.225 : --39--> 00000494_007.png | 37.47dB
25-12-12 13:06:45.224 : --40--> 00000500_006.png | 39.51dB
25-12-12 13:06:47.296 : --41--> 00000506_022.png | 36.12dB
25-12-12 13:06:49.082 : --42--> 00000521_000.png | 40.73dB
25-12-12 13:06:50.958 : --43--> 00000526_001.png | 40.01dB
25-12-12 13:06:53.174 : --44--> 00000533_003.png | 38.08dB
25-12-12 13:06:54.895 : --45--> 00000547_007.png | 39.43dB
25-12-12 13:06:56.780 : --46--> 00000556_003.png | 39.67dB
25-12-12 13:06:58.497 : --47--> 00000573_004.png | 33.81dB
25-12-12 13:07:00.213 : --48--> 00000591_008.png | 41.58dB
25-12-12 13:07:01.919 : --49--> 00000613_004.png | 35.20dB
25-12-12 13:07:03.803 : --50--> 00000623_001.png | 39.97dB
25-12-12 13:07:05.952 : --51--> 00000638_000.png | 39.99dB
25-12-12 13:07:07.762 : --52--> 00000659_001.png | 43.51dB
25-12-12 13:07:09.656 : --53--> 00000704_000.png | 41.09dB
25-12-12 13:07:11.621 : --54--> 00000720_000.png | 40.12dB
25-12-12 13:07:13.319 : --55--> 00000731_008.png | 39.78dB
25-12-12 13:07:15.003 : --56--> 00000743_002.png | 34.43dB
25-12-12 13:07:16.799 : --57--> 00000756_004.png | 38.40dB
25-12-12 13:07:18.429 : --58--> 00000766_010.png | 34.40dB
25-12-12 13:07:20.208 : --59--> 00000776_000.png | 37.14dB
25-12-12 13:07:22.039 : --60--> 00000777_000.png | 38.44dB
25-12-12 13:07:23.763 : --61--> 00000791_000.png | 42.92dB
25-12-12 13:07:25.620 : --62--> 00000798_027.png | 33.07dB
25-12-12 13:07:27.332 : --63--> 00000809_004.png | 39.57dB
25-12-12 13:07:29.587 : --64--> 00000827_003.png | 33.23dB
25-12-12 13:07:31.213 : --65--> 00000827_009.png | 35.98dB
25-12-12 13:07:32.837 : --66--> 00000830_002.png | 35.16dB
25-12-12 13:07:34.462 : --67--> 00000830_005.png | 44.17dB
25-12-12 13:07:36.255 : --68--> 00000853_001.png | 41.38dB
25-12-12 13:07:38.061 : --69--> 00000938_006.png | 35.09dB
25-12-12 13:07:39.742 : --70--> 00000949_000.png | 45.00dB
25-12-12 13:07:41.470 : --71--> 00001029_012.png | 40.37dB
25-12-12 13:07:43.114 : --72--> 00001031_003.png | 39.34dB
25-12-12 13:07:44.916 : --73--> 00001043_005.png | 40.43dB
25-12-12 13:07:46.737 : --74--> 00001075_013.png | 33.31dB
25-12-12 13:07:48.545 : --75--> 00001075_042.png | 41.29dB
25-12-12 13:07:50.370 : --76--> 00001086_000.png | 42.14dB
25-12-12 13:07:52.092 : --77--> 00001088_000.png | 39.44dB
25-12-12 13:07:53.993 : --78--> 00001093_012.png | 37.82dB
25-12-12 13:07:55.680 : --79--> 00001094_002.png | 37.61dB
25-12-12 13:07:57.335 : --80--> 00001110_001.png | 42.82dB
25-12-12 13:07:59.025 : --81--> 00001148_001.png | 40.45dB
25-12-12 13:08:00.885 : --82--> 00001157_005.png | 36.87dB
25-12-12 13:08:02.517 : --83--> 00001170_009.png | 45.65dB
25-12-12 13:08:04.425 : --84--> 00001170_037.png | 38.12dB
25-12-12 13:08:06.204 : --85--> 00001182_011.png | 42.40dB
25-12-12 13:08:08.094 : --86--> 00001187_000.png | 38.54dB
25-12-12 13:08:09.806 : --87--> 00001192_000.png | 40.77dB
25-12-12 13:08:11.663 : --88--> 00001194_004.png | 39.74dB
25-12-12 13:08:13.436 : --89--> 00001210_000.png | 38.04dB
25-12-12 13:08:15.176 : --90--> 00001236_000.png | 39.55dB
25-12-12 13:08:16.858 : --91--> 00001247_004.png | 43.98dB
25-12-12 13:08:18.670 : --92--> 00001250_010.png | 42.32dB
25-12-12 13:08:20.283 : --93--> 00001268_004.png | 45.32dB
25-12-12 13:08:22.073 : --94--> 00001278_011.png | 32.72dB
25-12-12 13:08:23.794 : --95--> 00001285_003.png | 35.00dB
25-12-12 13:08:25.480 : --96--> 00001294_000.png | 38.81dB
25-12-12 13:08:27.093 : --97--> 00001301_024.png | 33.96dB
25-12-12 13:08:29.329 : --98--> 00001304_006.png | 40.18dB
25-12-12 13:08:30.924 : --99--> 00001324_000.png | 41.46dB
25-12-12 13:08:32.834 : -100--> 00001330_004.png | 37.75dB
25-12-12 13:08:33.230 : <epoch:  8, iter:   7,000, Average PSNR : 38.87dB

25-12-12 13:08:53.807 : <epoch:  8, iter:   7,050, lr:5.000e-05> G_loss: 6.459e-03 
25-12-12 13:09:14.319 : <epoch:  8, iter:   7,100, lr:5.000e-05> G_loss: 6.325e-03 
25-12-12 13:09:34.847 : <epoch:  8, iter:   7,150, lr:5.000e-05> G_loss: 6.257e-03 
25-12-12 13:09:55.557 : <epoch:  8, iter:   7,200, lr:5.000e-05> G_loss: 6.307e-03 
25-12-12 13:10:16.136 : <epoch:  8, iter:   7,250, lr:5.000e-05> G_loss: 7.349e-03 
25-12-12 13:10:36.683 : <epoch:  8, iter:   7,300, lr:5.000e-05> G_loss: 1.155e-02 
25-12-12 13:10:57.198 : <epoch:  8, iter:   7,350, lr:5.000e-05> G_loss: 6.666e-03 
25-12-12 13:11:22.727 : <epoch:  9, iter:   7,400, lr:5.000e-05> G_loss: 8.327e-03 
25-12-12 13:11:43.444 : <epoch:  9, iter:   7,450, lr:5.000e-05> G_loss: 6.170e-03 
25-12-12 13:12:04.258 : <epoch:  9, iter:   7,500, lr:5.000e-05> G_loss: 8.215e-03 
25-12-12 13:12:04.258 : Saving the model.
25-12-12 13:12:08.168 : ---1--> 00000033_000.png | 39.62dB
25-12-12 13:12:09.734 : ---2--> 00000042_006.png | 34.77dB
25-12-12 13:12:11.283 : ---3--> 00000054_004.png | 41.55dB
25-12-12 13:12:12.828 : ---4--> 00000061_007.png | 33.39dB
25-12-12 13:12:14.376 : ---5--> 00000103_005.png | 39.42dB
25-12-12 13:12:15.930 : ---6--> 00000116_021.png | 39.17dB
25-12-12 13:12:17.484 : ---7--> 00000165_006.png | 39.73dB
25-12-12 13:12:19.036 : ---8--> 00000179_006.png | 42.85dB
25-12-12 13:12:20.575 : ---9--> 00000181_050.png | 35.28dB
25-12-12 13:12:22.117 : --10--> 00000211_024.png | 37.83dB
25-12-12 13:12:23.654 : --11--> 00000211_037.png | 40.91dB
25-12-12 13:12:25.247 : --12--> 00000246_017.png | 40.83dB
25-12-12 13:12:26.802 : --13--> 00000248_009.png | 34.97dB
25-12-12 13:12:28.372 : --14--> 00000248_022.png | 39.11dB
25-12-12 13:12:29.960 : --15--> 00000248_026.png | 40.53dB
25-12-12 13:12:31.547 : --16--> 00000255_001.png | 33.52dB
25-12-12 13:12:33.105 : --17--> 00000279_000.png | 39.54dB
25-12-12 13:12:34.707 : --18--> 00000289_007.png | 39.02dB
25-12-12 13:12:36.375 : --19--> 00000331_000.png | 41.75dB
25-12-12 13:12:37.944 : --20--> 00000339_000.png | 38.66dB
25-12-12 13:12:39.521 : --21--> 00000360_005.png | 40.26dB
25-12-12 13:12:41.119 : --22--> 00000381_004.png | 39.63dB
25-12-12 13:12:42.711 : --23--> 00000398_005.png | 38.88dB
25-12-12 13:12:44.286 : --24--> 00000398_007.png | 32.50dB
25-12-12 13:12:45.857 : --25--> 00000402_006.png | 33.95dB
25-12-12 13:12:47.457 : --26--> 00000417_002.png | 39.89dB
25-12-12 13:12:49.054 : --27--> 00000437_000.png | 38.61dB
25-12-12 13:12:50.635 : --28--> 00000440_000.png | 39.18dB
25-12-12 13:12:52.214 : --29--> 00000443_004.png | 33.58dB
25-12-12 13:12:53.803 : --30--> 00000446_000.png | 39.95dB
25-12-12 13:12:55.402 : --31--> 00000459_045.png | 32.39dB
25-12-12 13:12:56.982 : --32--> 00000468_006.png | 35.04dB
25-12-12 13:12:58.565 : --33--> 00000468_037.png | 39.63dB
25-12-12 13:13:00.143 : --34--> 00000468_047.png | 37.77dB
25-12-12 13:13:01.709 : --35--> 00000481_000.png | 39.48dB
25-12-12 13:13:03.292 : --36--> 00000491_009.png | 41.21dB
25-12-12 13:13:04.871 : --37--> 00000491_011.png | 40.30dB
25-12-12 13:13:06.455 : --38--> 00000491_014.png | 37.65dB
25-12-12 13:13:08.055 : --39--> 00000494_007.png | 37.34dB
25-12-12 13:13:09.643 : --40--> 00000500_006.png | 39.12dB
25-12-12 13:13:11.222 : --41--> 00000506_022.png | 36.08dB
25-12-12 13:13:12.830 : --42--> 00000521_000.png | 40.05dB
25-12-12 13:13:14.401 : --43--> 00000526_001.png | 39.84dB
25-12-12 13:13:15.999 : --44--> 00000533_003.png | 37.91dB
25-12-12 13:13:17.588 : --45--> 00000547_007.png | 39.03dB
25-12-12 13:13:19.173 : --46--> 00000556_003.png | 39.31dB
25-12-12 13:13:20.753 : --47--> 00000573_004.png | 33.71dB
25-12-12 13:13:22.324 : --48--> 00000591_008.png | 40.99dB
25-12-12 13:13:23.910 : --49--> 00000613_004.png | 35.10dB
25-12-12 13:13:25.488 : --50--> 00000623_001.png | 39.78dB
25-12-12 13:13:27.075 : --51--> 00000638_000.png | 39.62dB
25-12-12 13:13:28.642 : --52--> 00000659_001.png | 42.19dB
25-12-12 13:13:30.309 : --53--> 00000704_000.png | 40.27dB
25-12-12 13:13:31.927 : --54--> 00000720_000.png | 39.82dB
25-12-12 13:13:33.580 : --55--> 00000731_008.png | 39.43dB
25-12-12 13:13:35.176 : --56--> 00000743_002.png | 34.32dB
25-12-12 13:13:36.736 : --57--> 00000756_004.png | 38.07dB
25-12-12 13:13:38.304 : --58--> 00000766_010.png | 34.38dB
25-12-12 13:13:39.876 : --59--> 00000776_000.png | 36.75dB
25-12-12 13:13:41.454 : --60--> 00000777_000.png | 38.19dB
25-12-12 13:13:43.031 : --61--> 00000791_000.png | 41.43dB
25-12-12 13:13:44.588 : --62--> 00000798_027.png | 33.06dB
25-12-12 13:13:46.150 : --63--> 00000809_004.png | 39.30dB
25-12-12 13:13:47.746 : --64--> 00000827_003.png | 33.19dB
25-12-12 13:13:49.329 : --65--> 00000827_009.png | 35.97dB
25-12-12 13:13:50.924 : --66--> 00000830_002.png | 35.06dB
25-12-12 13:13:52.510 : --67--> 00000830_005.png | 44.10dB
25-12-12 13:13:54.087 : --68--> 00000853_001.png | 40.50dB
25-12-12 13:13:55.663 : --69--> 00000938_006.png | 34.93dB
25-12-12 13:13:57.261 : --70--> 00000949_000.png | 43.75dB
25-12-12 13:13:58.845 : --71--> 00001029_012.png | 40.08dB
25-12-12 13:14:00.447 : --72--> 00001031_003.png | 38.80dB
25-12-12 13:14:02.025 : --73--> 00001043_005.png | 40.24dB
25-12-12 13:14:03.613 : --74--> 00001075_013.png | 33.31dB
25-12-12 13:14:05.192 : --75--> 00001075_042.png | 40.17dB
25-12-12 13:14:06.767 : --76--> 00001086_000.png | 42.10dB
25-12-12 13:14:08.358 : --77--> 00001088_000.png | 38.97dB
25-12-12 13:14:09.964 : --78--> 00001093_012.png | 37.68dB
25-12-12 13:14:11.575 : --79--> 00001094_002.png | 37.63dB
25-12-12 13:14:13.174 : --80--> 00001110_001.png | 41.94dB
25-12-12 13:14:14.758 : --81--> 00001148_001.png | 40.00dB
25-12-12 13:14:16.339 : --82--> 00001157_005.png | 36.51dB
25-12-12 13:14:17.911 : --83--> 00001170_009.png | 44.11dB
25-12-12 13:14:19.477 : --84--> 00001170_037.png | 37.86dB
25-12-12 13:14:21.071 : --85--> 00001182_011.png | 41.07dB
25-12-12 13:14:22.666 : --86--> 00001187_000.png | 38.10dB
25-12-12 13:14:24.276 : --87--> 00001192_000.png | 40.23dB
25-12-12 13:14:25.871 : --88--> 00001194_004.png | 39.64dB
25-12-12 13:14:27.452 : --89--> 00001210_000.png | 37.66dB
25-12-12 13:14:29.031 : --90--> 00001236_000.png | 39.34dB
25-12-12 13:14:30.632 : --91--> 00001247_004.png | 42.85dB
25-12-12 13:14:32.228 : --92--> 00001250_010.png | 42.06dB
25-12-12 13:14:33.800 : --93--> 00001268_004.png | 43.88dB
25-12-12 13:14:35.384 : --94--> 00001278_011.png | 32.72dB
25-12-12 13:14:36.941 : --95--> 00001285_003.png | 35.00dB
25-12-12 13:14:38.513 : --96--> 00001294_000.png | 38.52dB
25-12-12 13:14:40.066 : --97--> 00001301_024.png | 33.92dB
25-12-12 13:14:41.656 : --98--> 00001304_006.png | 39.88dB
25-12-12 13:14:43.210 : --99--> 00001324_000.png | 40.52dB
25-12-12 13:14:44.767 : -100--> 00001330_004.png | 37.61dB
25-12-12 13:14:45.174 : <epoch:  9, iter:   7,500, Average PSNR : 38.47dB

25-12-12 13:15:05.712 : <epoch:  9, iter:   7,550, lr:5.000e-05> G_loss: 6.217e-03 
25-12-12 13:15:26.272 : <epoch:  9, iter:   7,600, lr:5.000e-05> G_loss: 6.567e-03 
25-12-12 13:15:46.930 : <epoch:  9, iter:   7,650, lr:5.000e-05> G_loss: 9.161e-03 
25-12-12 13:16:07.602 : <epoch:  9, iter:   7,700, lr:5.000e-05> G_loss: 6.153e-03 
25-12-12 13:16:28.114 : <epoch:  9, iter:   7,750, lr:5.000e-05> G_loss: 6.070e-03 
25-12-12 13:16:48.750 : <epoch:  9, iter:   7,800, lr:5.000e-05> G_loss: 6.720e-03 
25-12-12 13:17:09.267 : <epoch:  9, iter:   7,850, lr:5.000e-05> G_loss: 5.275e-03 
25-12-12 13:17:29.802 : <epoch:  9, iter:   7,900, lr:5.000e-05> G_loss: 3.375e-03 
25-12-12 13:17:50.563 : <epoch:  9, iter:   7,950, lr:5.000e-05> G_loss: 7.792e-03 
25-12-12 13:18:11.268 : <epoch:  9, iter:   8,000, lr:5.000e-05> G_loss: 5.886e-03 
25-12-12 13:18:11.268 : Saving the model.
25-12-12 13:18:15.205 : ---1--> 00000033_000.png | 39.98dB
25-12-12 13:18:16.754 : ---2--> 00000042_006.png | 34.92dB
25-12-12 13:18:18.292 : ---3--> 00000054_004.png | 44.31dB
25-12-12 13:18:19.837 : ---4--> 00000061_007.png | 33.45dB
25-12-12 13:18:21.380 : ---5--> 00000103_005.png | 39.85dB
25-12-12 13:18:22.945 : ---6--> 00000116_021.png | 39.59dB
25-12-12 13:18:24.502 : ---7--> 00000165_006.png | 40.85dB
25-12-12 13:18:26.070 : ---8--> 00000179_006.png | 43.29dB
25-12-12 13:18:27.630 : ---9--> 00000181_050.png | 35.38dB
25-12-12 13:18:29.174 : --10--> 00000211_024.png | 37.93dB
25-12-12 13:18:30.731 : --11--> 00000211_037.png | 41.12dB
25-12-12 13:18:32.298 : --12--> 00000246_017.png | 41.47dB
25-12-12 13:18:33.863 : --13--> 00000248_009.png | 35.08dB
25-12-12 13:18:35.420 : --14--> 00000248_022.png | 39.47dB
25-12-12 13:18:36.978 : --15--> 00000248_026.png | 41.51dB
25-12-12 13:18:38.556 : --16--> 00000255_001.png | 33.59dB
25-12-12 13:18:40.153 : --17--> 00000279_000.png | 39.87dB
25-12-12 13:18:41.715 : --18--> 00000289_007.png | 39.47dB
25-12-12 13:18:43.297 : --19--> 00000331_000.png | 42.77dB
25-12-12 13:18:44.879 : --20--> 00000339_000.png | 38.91dB
25-12-12 13:18:46.458 : --21--> 00000360_005.png | 41.22dB
25-12-12 13:18:48.034 : --22--> 00000381_004.png | 40.11dB
25-12-12 13:18:49.624 : --23--> 00000398_005.png | 39.28dB
25-12-12 13:18:51.229 : --24--> 00000398_007.png | 32.60dB
25-12-12 13:18:52.801 : --25--> 00000402_006.png | 34.00dB
25-12-12 13:18:54.399 : --26--> 00000417_002.png | 40.22dB
25-12-12 13:18:55.979 : --27--> 00000437_000.png | 38.90dB
25-12-12 13:18:57.560 : --28--> 00000440_000.png | 39.58dB
25-12-12 13:18:59.129 : --29--> 00000443_004.png | 33.62dB
25-12-12 13:19:00.735 : --30--> 00000446_000.png | 40.39dB
25-12-12 13:19:02.315 : --31--> 00000459_045.png | 32.46dB
25-12-12 13:19:03.896 : --32--> 00000468_006.png | 35.13dB
25-12-12 13:19:05.493 : --33--> 00000468_037.png | 39.95dB
25-12-12 13:19:07.090 : --34--> 00000468_047.png | 37.86dB
25-12-12 13:19:08.693 : --35--> 00000481_000.png | 40.35dB
25-12-12 13:19:10.262 : --36--> 00000491_009.png | 41.27dB
25-12-12 13:19:11.866 : --37--> 00000491_011.png | 40.33dB
25-12-12 13:19:13.469 : --38--> 00000491_014.png | 37.88dB
25-12-12 13:19:15.069 : --39--> 00000494_007.png | 37.54dB
25-12-12 13:19:16.681 : --40--> 00000500_006.png | 39.53dB
25-12-12 13:19:18.273 : --41--> 00000506_022.png | 36.21dB
25-12-12 13:19:19.884 : --42--> 00000521_000.png | 40.77dB
25-12-12 13:19:21.477 : --43--> 00000526_001.png | 40.09dB
25-12-12 13:19:23.056 : --44--> 00000533_003.png | 38.12dB
25-12-12 13:19:24.615 : --45--> 00000547_007.png | 39.45dB
25-12-12 13:19:26.191 : --46--> 00000556_003.png | 39.72dB
25-12-12 13:19:27.775 : --47--> 00000573_004.png | 33.88dB
25-12-12 13:19:29.366 : --48--> 00000591_008.png | 41.61dB
25-12-12 13:19:30.952 : --49--> 00000613_004.png | 35.32dB
25-12-12 13:19:32.531 : --50--> 00000623_001.png | 40.02dB
25-12-12 13:19:34.127 : --51--> 00000638_000.png | 40.01dB
25-12-12 13:19:35.730 : --52--> 00000659_001.png | 43.50dB
25-12-12 13:19:37.331 : --53--> 00000704_000.png | 41.09dB
25-12-12 13:19:38.918 : --54--> 00000720_000.png | 40.16dB
25-12-12 13:19:40.499 : --55--> 00000731_008.png | 39.81dB
25-12-12 13:19:42.101 : --56--> 00000743_002.png | 34.47dB
25-12-12 13:19:43.685 : --57--> 00000756_004.png | 38.54dB
25-12-12 13:19:45.278 : --58--> 00000766_010.png | 34.47dB
25-12-12 13:19:46.887 : --59--> 00000776_000.png | 36.89dB
25-12-12 13:19:48.467 : --60--> 00000777_000.png | 38.53dB
25-12-12 13:19:50.049 : --61--> 00000791_000.png | 42.94dB
25-12-12 13:19:51.609 : --62--> 00000798_027.png | 33.13dB
25-12-12 13:19:53.190 : --63--> 00000809_004.png | 39.59dB
25-12-12 13:19:54.768 : --64--> 00000827_003.png | 33.21dB
25-12-12 13:19:56.323 : --65--> 00000827_009.png | 36.08dB
25-12-12 13:19:57.881 : --66--> 00000830_002.png | 35.23dB
25-12-12 13:19:59.467 : --67--> 00000830_005.png | 44.16dB
25-12-12 13:20:01.082 : --68--> 00000853_001.png | 41.45dB
25-12-12 13:20:02.658 : --69--> 00000938_006.png | 35.19dB
25-12-12 13:20:04.249 : --70--> 00000949_000.png | 44.97dB
25-12-12 13:20:05.836 : --71--> 00001029_012.png | 40.44dB
25-12-12 13:20:07.413 : --72--> 00001031_003.png | 39.36dB
25-12-12 13:20:08.989 : --73--> 00001043_005.png | 40.43dB
25-12-12 13:20:10.569 : --74--> 00001075_013.png | 33.38dB
25-12-12 13:20:12.162 : --75--> 00001075_042.png | 41.32dB
25-12-12 13:20:13.736 : --76--> 00001086_000.png | 42.20dB
25-12-12 13:20:15.318 : --77--> 00001088_000.png | 39.48dB
25-12-12 13:20:16.882 : --78--> 00001093_012.png | 37.90dB
25-12-12 13:20:18.433 : --79--> 00001094_002.png | 37.66dB
25-12-12 13:20:20.014 : --80--> 00001110_001.png | 42.79dB
25-12-12 13:20:21.574 : --81--> 00001148_001.png | 40.52dB
25-12-12 13:20:23.144 : --82--> 00001157_005.png | 37.05dB
25-12-12 13:20:24.727 : --83--> 00001170_009.png | 45.61dB
25-12-12 13:20:26.309 : --84--> 00001170_037.png | 38.28dB
25-12-12 13:20:27.885 : --85--> 00001182_011.png | 42.39dB
25-12-12 13:20:29.449 : --86--> 00001187_000.png | 38.60dB
25-12-12 13:20:31.062 : --87--> 00001192_000.png | 40.79dB
25-12-12 13:20:32.619 : --88--> 00001194_004.png | 39.79dB
25-12-12 13:20:34.187 : --89--> 00001210_000.png | 37.73dB
25-12-12 13:20:35.741 : --90--> 00001236_000.png | 39.59dB
25-12-12 13:20:37.292 : --91--> 00001247_004.png | 43.99dB
25-12-12 13:20:38.877 : --92--> 00001250_010.png | 42.34dB
25-12-12 13:20:40.466 : --93--> 00001268_004.png | 45.28dB
25-12-12 13:20:42.035 : --94--> 00001278_011.png | 32.77dB
25-12-12 13:20:43.654 : --95--> 00001285_003.png | 35.06dB
25-12-12 13:20:45.220 : --96--> 00001294_000.png | 38.87dB
25-12-12 13:20:46.798 : --97--> 00001301_024.png | 34.03dB
25-12-12 13:20:48.382 : --98--> 00001304_006.png | 40.25dB
25-12-12 13:20:49.967 : --99--> 00001324_000.png | 41.50dB
25-12-12 13:20:51.539 : -100--> 00001330_004.png | 37.81dB
25-12-12 13:20:51.944 : <epoch:  9, iter:   8,000, Average PSNR : 38.91dB

25-12-12 13:21:12.614 : <epoch:  9, iter:   8,050, lr:5.000e-05> G_loss: 4.847e-03 
25-12-12 13:21:33.280 : <epoch:  9, iter:   8,100, lr:5.000e-05> G_loss: 7.605e-03 
25-12-12 13:21:53.887 : <epoch:  9, iter:   8,150, lr:5.000e-05> G_loss: 7.288e-03 
25-12-12 13:22:19.502 : <epoch: 10, iter:   8,200, lr:5.000e-05> G_loss: 5.764e-03 
25-12-12 13:22:40.336 : <epoch: 10, iter:   8,250, lr:5.000e-05> G_loss: 4.511e-03 
25-12-12 13:23:01.014 : <epoch: 10, iter:   8,300, lr:5.000e-05> G_loss: 6.115e-03 
25-12-12 13:23:21.522 : <epoch: 10, iter:   8,350, lr:5.000e-05> G_loss: 5.904e-03 
25-12-12 13:23:42.041 : <epoch: 10, iter:   8,400, lr:5.000e-05> G_loss: 8.006e-03 
25-12-12 13:24:02.646 : <epoch: 10, iter:   8,450, lr:5.000e-05> G_loss: 6.262e-03 
25-12-12 13:24:23.374 : <epoch: 10, iter:   8,500, lr:5.000e-05> G_loss: 6.982e-03 
25-12-12 13:24:23.374 : Saving the model.
25-12-12 13:24:27.425 : ---1--> 00000033_000.png | 39.54dB
25-12-12 13:24:29.334 : ---2--> 00000042_006.png | 34.74dB
25-12-12 13:24:31.242 : ---3--> 00000054_004.png | 43.30dB
25-12-12 13:24:33.027 : ---4--> 00000061_007.png | 33.36dB
25-12-12 13:24:34.834 : ---5--> 00000103_005.png | 39.43dB
25-12-12 13:24:36.473 : ---6--> 00000116_021.png | 39.15dB
25-12-12 13:24:38.247 : ---7--> 00000165_006.png | 41.11dB
25-12-12 13:24:40.178 : ---8--> 00000179_006.png | 42.34dB
25-12-12 13:24:42.476 : ---9--> 00000181_050.png | 35.19dB
25-12-12 13:24:44.330 : --10--> 00000211_024.png | 37.65dB
25-12-12 13:24:46.013 : --11--> 00000211_037.png | 40.71dB
25-12-12 13:24:47.820 : --12--> 00000246_017.png | 40.87dB
25-12-12 13:24:50.103 : --13--> 00000248_009.png | 34.92dB
25-12-12 13:24:52.173 : --14--> 00000248_022.png | 39.11dB
25-12-12 13:24:54.121 : --15--> 00000248_026.png | 40.96dB
25-12-12 13:24:55.788 : --16--> 00000255_001.png | 33.50dB
25-12-12 13:24:57.705 : --17--> 00000279_000.png | 39.43dB
25-12-12 13:24:59.380 : --18--> 00000289_007.png | 39.10dB
25-12-12 13:25:01.199 : --19--> 00000331_000.png | 42.14dB
25-12-12 13:25:03.125 : --20--> 00000339_000.png | 38.57dB
25-12-12 13:25:05.314 : --21--> 00000360_005.png | 40.69dB
25-12-12 13:25:07.009 : --22--> 00000381_004.png | 39.70dB
25-12-12 13:25:08.648 : --23--> 00000398_005.png | 38.92dB
25-12-12 13:25:10.487 : --24--> 00000398_007.png | 32.59dB
25-12-12 13:25:12.384 : --25--> 00000402_006.png | 33.88dB
25-12-12 13:25:14.165 : --26--> 00000417_002.png | 39.75dB
25-12-12 13:25:16.003 : --27--> 00000437_000.png | 38.55dB
25-12-12 13:25:17.732 : --28--> 00000440_000.png | 39.15dB
25-12-12 13:25:19.518 : --29--> 00000443_004.png | 33.54dB
25-12-12 13:25:21.235 : --30--> 00000446_000.png | 39.93dB
25-12-12 13:25:22.934 : --31--> 00000459_045.png | 32.46dB
25-12-12 13:25:24.865 : --32--> 00000468_006.png | 34.99dB
25-12-12 13:25:26.675 : --33--> 00000468_037.png | 39.55dB
25-12-12 13:25:28.548 : --34--> 00000468_047.png | 37.53dB
25-12-12 13:25:30.464 : --35--> 00000481_000.png | 39.78dB
25-12-12 13:25:32.141 : --36--> 00000491_009.png | 40.80dB
25-12-12 13:25:34.079 : --37--> 00000491_011.png | 39.90dB
25-12-12 13:25:35.787 : --38--> 00000491_014.png | 37.58dB
25-12-12 13:25:37.527 : --39--> 00000494_007.png | 37.27dB
25-12-12 13:25:39.227 : --40--> 00000500_006.png | 39.18dB
25-12-12 13:25:40.981 : --41--> 00000506_022.png | 36.03dB
25-12-12 13:25:43.221 : --42--> 00000521_000.png | 40.33dB
25-12-12 13:25:44.950 : --43--> 00000526_001.png | 39.63dB
25-12-12 13:25:47.167 : --44--> 00000533_003.png | 37.83dB
25-12-12 13:25:49.382 : --45--> 00000547_007.png | 39.05dB
25-12-12 13:25:51.290 : --46--> 00000556_003.png | 39.21dB
25-12-12 13:25:53.501 : --47--> 00000573_004.png | 33.79dB
25-12-12 13:25:55.439 : --48--> 00000591_008.png | 41.01dB
25-12-12 13:25:57.210 : --49--> 00000613_004.png | 35.30dB
25-12-12 13:25:59.083 : --50--> 00000623_001.png | 39.56dB
25-12-12 13:26:01.317 : --51--> 00000638_000.png | 39.57dB
25-12-12 13:26:03.513 : --52--> 00000659_001.png | 42.75dB
25-12-12 13:26:05.278 : --53--> 00000704_000.png | 40.58dB
25-12-12 13:26:07.111 : --54--> 00000720_000.png | 39.63dB
25-12-12 13:26:08.798 : --55--> 00000731_008.png | 39.42dB
25-12-12 13:26:10.475 : --56--> 00000743_002.png | 34.67dB
25-12-12 13:26:12.382 : --57--> 00000756_004.png | 38.43dB
25-12-12 13:26:14.188 : --58--> 00000766_010.png | 34.34dB
25-12-12 13:26:16.022 : --59--> 00000776_000.png | 36.74dB
25-12-12 13:26:17.684 : --60--> 00000777_000.png | 38.54dB
25-12-12 13:26:19.504 : --61--> 00000791_000.png | 42.13dB
25-12-12 13:26:21.313 : --62--> 00000798_027.png | 33.05dB
25-12-12 13:26:23.042 : --63--> 00000809_004.png | 39.27dB
25-12-12 13:26:24.783 : --64--> 00000827_003.png | 33.13dB
25-12-12 13:26:26.522 : --65--> 00000827_009.png | 35.92dB
25-12-12 13:26:28.406 : --66--> 00000830_002.png | 35.11dB
25-12-12 13:26:30.230 : --67--> 00000830_005.png | 43.10dB
25-12-12 13:26:32.132 : --68--> 00000853_001.png | 40.86dB
25-12-12 13:26:33.960 : --69--> 00000938_006.png | 35.00dB
25-12-12 13:26:35.796 : --70--> 00000949_000.png | 43.89dB
25-12-12 13:26:37.657 : --71--> 00001029_012.png | 39.99dB
25-12-12 13:26:39.509 : --72--> 00001031_003.png | 38.96dB
25-12-12 13:26:41.389 : --73--> 00001043_005.png | 40.00dB
25-12-12 13:26:43.233 : --74--> 00001075_013.png | 33.26dB
25-12-12 13:26:45.107 : --75--> 00001075_042.png | 40.85dB
25-12-12 13:26:46.830 : --76--> 00001086_000.png | 41.49dB
25-12-12 13:26:48.641 : --77--> 00001088_000.png | 39.09dB
25-12-12 13:26:50.465 : --78--> 00001093_012.png | 37.59dB
25-12-12 13:26:52.678 : --79--> 00001094_002.png | 37.52dB
25-12-12 13:26:54.353 : --80--> 00001110_001.png | 42.06dB
25-12-12 13:26:56.041 : --81--> 00001148_001.png | 40.09dB
25-12-12 13:26:57.800 : --82--> 00001157_005.png | 36.60dB
25-12-12 13:26:59.761 : --83--> 00001170_009.png | 44.43dB
25-12-12 13:27:01.474 : --84--> 00001170_037.png | 38.18dB
25-12-12 13:27:03.682 : --85--> 00001182_011.png | 41.71dB
25-12-12 13:27:05.487 : --86--> 00001187_000.png | 38.36dB
25-12-12 13:27:07.397 : --87--> 00001192_000.png | 40.31dB
25-12-12 13:27:09.066 : --88--> 00001194_004.png | 39.34dB
25-12-12 13:27:10.797 : --89--> 00001210_000.png | 38.54dB
25-12-12 13:27:12.479 : --90--> 00001236_000.png | 39.23dB
25-12-12 13:27:14.122 : --91--> 00001247_004.png | 43.07dB
25-12-12 13:27:15.877 : --92--> 00001250_010.png | 41.73dB
25-12-12 13:27:17.680 : --93--> 00001268_004.png | 44.17dB
25-12-12 13:27:19.533 : --94--> 00001278_011.png | 32.70dB
25-12-12 13:27:21.153 : --95--> 00001285_003.png | 34.96dB
25-12-12 13:27:23.050 : --96--> 00001294_000.png | 38.42dB
25-12-12 13:27:24.816 : --97--> 00001301_024.png | 33.89dB
25-12-12 13:27:26.792 : --98--> 00001304_006.png | 39.75dB
25-12-12 13:27:28.623 : --99--> 00001324_000.png | 40.98dB
25-12-12 13:27:30.490 : -100--> 00001330_004.png | 37.57dB
25-12-12 13:27:30.859 : <epoch: 10, iter:   8,500, Average PSNR : 38.54dB

25-12-12 13:27:51.381 : <epoch: 10, iter:   8,550, lr:5.000e-05> G_loss: 5.250e-03 
25-12-12 13:28:11.905 : <epoch: 10, iter:   8,600, lr:5.000e-05> G_loss: 4.485e-03 
25-12-12 13:28:32.559 : <epoch: 10, iter:   8,650, lr:5.000e-05> G_loss: 4.700e-03 
25-12-12 13:28:53.281 : <epoch: 10, iter:   8,700, lr:5.000e-05> G_loss: 7.582e-03 
25-12-12 13:29:13.854 : <epoch: 10, iter:   8,750, lr:5.000e-05> G_loss: 9.812e-03 
25-12-12 13:29:34.332 : <epoch: 10, iter:   8,800, lr:5.000e-05> G_loss: 4.986e-03 
25-12-12 13:29:54.920 : <epoch: 10, iter:   8,850, lr:5.000e-05> G_loss: 9.014e-03 
25-12-12 13:30:15.620 : <epoch: 10, iter:   8,900, lr:5.000e-05> G_loss: 7.404e-03 
25-12-12 13:30:40.987 : <epoch: 11, iter:   8,950, lr:5.000e-05> G_loss: 4.507e-03 
25-12-12 13:31:01.820 : <epoch: 11, iter:   9,000, lr:5.000e-05> G_loss: 3.211e-03 
25-12-12 13:31:01.821 : Saving the model.
25-12-12 13:31:05.707 : ---1--> 00000033_000.png | 39.89dB
25-12-12 13:31:07.316 : ---2--> 00000042_006.png | 34.89dB
25-12-12 13:31:08.892 : ---3--> 00000054_004.png | 43.80dB
25-12-12 13:31:10.446 : ---4--> 00000061_007.png | 33.44dB
25-12-12 13:31:12.045 : ---5--> 00000103_005.png | 39.76dB
25-12-12 13:31:13.649 : ---6--> 00000116_021.png | 39.57dB
25-12-12 13:31:15.250 : ---7--> 00000165_006.png | 40.71dB
25-12-12 13:31:16.845 : ---8--> 00000179_006.png | 43.13dB
25-12-12 13:31:18.442 : ---9--> 00000181_050.png | 35.33dB
25-12-12 13:31:20.025 : --10--> 00000211_024.png | 37.89dB
25-12-12 13:31:21.619 : --11--> 00000211_037.png | 40.89dB
25-12-12 13:31:23.222 : --12--> 00000246_017.png | 41.26dB
25-12-12 13:31:24.797 : --13--> 00000248_009.png | 35.06dB
25-12-12 13:31:26.395 : --14--> 00000248_022.png | 39.35dB
25-12-12 13:31:27.995 : --15--> 00000248_026.png | 41.36dB
25-12-12 13:31:29.578 : --16--> 00000255_001.png | 33.60dB
25-12-12 13:31:31.195 : --17--> 00000279_000.png | 39.81dB
25-12-12 13:31:32.792 : --18--> 00000289_007.png | 39.32dB
25-12-12 13:31:34.363 : --19--> 00000331_000.png | 42.60dB
25-12-12 13:31:35.979 : --20--> 00000339_000.png | 38.86dB
25-12-12 13:31:37.569 : --21--> 00000360_005.png | 41.11dB
25-12-12 13:31:39.144 : --22--> 00000381_004.png | 40.00dB
25-12-12 13:31:40.742 : --23--> 00000398_005.png | 39.18dB
25-12-12 13:31:42.293 : --24--> 00000398_007.png | 32.72dB
25-12-12 13:31:43.858 : --25--> 00000402_006.png | 33.98dB
25-12-12 13:31:45.440 : --26--> 00000417_002.png | 40.06dB
25-12-12 13:31:47.011 : --27--> 00000437_000.png | 38.86dB
25-12-12 13:31:48.588 : --28--> 00000440_000.png | 39.47dB
25-12-12 13:31:50.164 : --29--> 00000443_004.png | 33.62dB
25-12-12 13:31:51.793 : --30--> 00000446_000.png | 40.27dB
25-12-12 13:31:53.376 : --31--> 00000459_045.png | 32.53dB
25-12-12 13:31:54.959 : --32--> 00000468_006.png | 35.08dB
25-12-12 13:31:56.527 : --33--> 00000468_037.png | 39.84dB
25-12-12 13:31:58.120 : --34--> 00000468_047.png | 37.88dB
25-12-12 13:31:59.704 : --35--> 00000481_000.png | 40.88dB
25-12-12 13:32:01.282 : --36--> 00000491_009.png | 41.10dB
25-12-12 13:32:02.863 : --37--> 00000491_011.png | 40.24dB
25-12-12 13:32:04.454 : --38--> 00000491_014.png | 37.91dB
25-12-12 13:32:06.031 : --39--> 00000494_007.png | 37.51dB
25-12-12 13:32:07.610 : --40--> 00000500_006.png | 39.37dB
25-12-12 13:32:09.183 : --41--> 00000506_022.png | 36.14dB
25-12-12 13:32:10.770 : --42--> 00000521_000.png | 40.69dB
25-12-12 13:32:12.348 : --43--> 00000526_001.png | 39.97dB
25-12-12 13:32:13.971 : --44--> 00000533_003.png | 38.12dB
25-12-12 13:32:15.575 : --45--> 00000547_007.png | 39.35dB
25-12-12 13:32:17.159 : --46--> 00000556_003.png | 39.63dB
25-12-12 13:32:18.759 : --47--> 00000573_004.png | 33.82dB
25-12-12 13:32:20.390 : --48--> 00000591_008.png | 41.41dB
25-12-12 13:32:22.014 : --49--> 00000613_004.png | 34.95dB
25-12-12 13:32:23.661 : --50--> 00000623_001.png | 39.93dB
25-12-12 13:32:25.268 : --51--> 00000638_000.png | 39.87dB
25-12-12 13:32:26.872 : --52--> 00000659_001.png | 43.24dB
25-12-12 13:32:28.470 : --53--> 00000704_000.png | 40.94dB
25-12-12 13:32:30.053 : --54--> 00000720_000.png | 40.09dB
25-12-12 13:32:31.635 : --55--> 00000731_008.png | 39.68dB
25-12-12 13:32:33.230 : --56--> 00000743_002.png | 34.27dB
25-12-12 13:32:34.807 : --57--> 00000756_004.png | 38.78dB
25-12-12 13:32:36.406 : --58--> 00000766_010.png | 34.43dB
25-12-12 13:32:37.987 : --59--> 00000776_000.png | 36.98dB
25-12-12 13:32:39.579 : --60--> 00000777_000.png | 39.01dB
25-12-12 13:32:41.179 : --61--> 00000791_000.png | 42.68dB
25-12-12 13:32:42.760 : --62--> 00000798_027.png | 33.12dB
25-12-12 13:32:44.379 : --63--> 00000809_004.png | 39.45dB
25-12-12 13:32:45.972 : --64--> 00000827_003.png | 33.19dB
25-12-12 13:32:47.569 : --65--> 00000827_009.png | 36.00dB
25-12-12 13:32:49.147 : --66--> 00000830_002.png | 35.14dB
25-12-12 13:32:50.765 : --67--> 00000830_005.png | 43.93dB
25-12-12 13:32:52.352 : --68--> 00000853_001.png | 41.29dB
25-12-12 13:32:53.929 : --69--> 00000938_006.png | 35.12dB
25-12-12 13:32:55.502 : --70--> 00000949_000.png | 44.67dB
25-12-12 13:32:57.077 : --71--> 00001029_012.png | 40.24dB
25-12-12 13:32:58.636 : --72--> 00001031_003.png | 39.23dB
25-12-12 13:33:00.212 : --73--> 00001043_005.png | 40.24dB
25-12-12 13:33:01.760 : --74--> 00001075_013.png | 33.34dB
25-12-12 13:33:03.317 : --75--> 00001075_042.png | 41.08dB
25-12-12 13:33:04.876 : --76--> 00001086_000.png | 42.08dB
25-12-12 13:33:06.456 : --77--> 00001088_000.png | 39.39dB
25-12-12 13:33:08.026 : --78--> 00001093_012.png | 37.78dB
25-12-12 13:33:09.598 : --79--> 00001094_002.png | 37.67dB
25-12-12 13:33:11.216 : --80--> 00001110_001.png | 42.47dB
25-12-12 13:33:12.840 : --81--> 00001148_001.png | 40.48dB
25-12-12 13:33:14.440 : --82--> 00001157_005.png | 37.42dB
25-12-12 13:33:16.005 : --83--> 00001170_009.png | 45.24dB
25-12-12 13:33:17.582 : --84--> 00001170_037.png | 38.35dB
25-12-12 13:33:19.152 : --85--> 00001182_011.png | 42.20dB
25-12-12 13:33:20.750 : --86--> 00001187_000.png | 38.53dB
25-12-12 13:33:22.337 : --87--> 00001192_000.png | 40.62dB
25-12-12 13:33:23.944 : --88--> 00001194_004.png | 39.68dB
25-12-12 13:33:25.537 : --89--> 00001210_000.png | 37.68dB
25-12-12 13:33:27.097 : --90--> 00001236_000.png | 39.49dB
25-12-12 13:33:28.669 : --91--> 00001247_004.png | 43.75dB
25-12-12 13:33:30.252 : --92--> 00001250_010.png | 42.25dB
25-12-12 13:33:31.845 : --93--> 00001268_004.png | 44.94dB
25-12-12 13:33:33.495 : --94--> 00001278_011.png | 32.74dB
25-12-12 13:33:35.085 : --95--> 00001285_003.png | 35.03dB
25-12-12 13:33:36.690 : --96--> 00001294_000.png | 38.76dB
25-12-12 13:33:38.280 : --97--> 00001301_024.png | 34.00dB
25-12-12 13:33:39.893 : --98--> 00001304_006.png | 40.16dB
25-12-12 13:33:41.470 : --99--> 00001324_000.png | 41.39dB
25-12-12 13:33:43.052 : -100--> 00001330_004.png | 37.75dB
25-12-12 13:33:43.433 : <epoch: 11, iter:   9,000, Average PSNR : 38.82dB

25-12-12 13:34:04.245 : <epoch: 11, iter:   9,050, lr:5.000e-05> G_loss: 5.814e-03 
25-12-12 13:34:24.744 : <epoch: 11, iter:   9,100, lr:5.000e-05> G_loss: 6.815e-03 
25-12-12 13:34:45.226 : <epoch: 11, iter:   9,150, lr:5.000e-05> G_loss: 7.732e-03 
25-12-12 13:35:05.956 : <epoch: 11, iter:   9,200, lr:5.000e-05> G_loss: 3.672e-03 
25-12-12 13:35:26.828 : <epoch: 11, iter:   9,250, lr:5.000e-05> G_loss: 7.316e-03 
25-12-12 13:35:47.281 : <epoch: 11, iter:   9,300, lr:5.000e-05> G_loss: 5.876e-03 
25-12-12 13:36:07.697 : <epoch: 11, iter:   9,350, lr:5.000e-05> G_loss: 8.270e-03 
25-12-12 13:36:28.456 : <epoch: 11, iter:   9,400, lr:5.000e-05> G_loss: 5.397e-03 
25-12-12 13:36:49.197 : <epoch: 11, iter:   9,450, lr:5.000e-05> G_loss: 4.750e-03 
25-12-12 13:37:09.651 : <epoch: 11, iter:   9,500, lr:5.000e-05> G_loss: 7.926e-03 
25-12-12 13:37:09.651 : Saving the model.
25-12-12 13:37:13.529 : ---1--> 00000033_000.png | 39.96dB
25-12-12 13:37:15.083 : ---2--> 00000042_006.png | 34.97dB
25-12-12 13:37:16.628 : ---3--> 00000054_004.png | 44.15dB
25-12-12 13:37:18.185 : ---4--> 00000061_007.png | 33.46dB
25-12-12 13:37:19.743 : ---5--> 00000103_005.png | 39.81dB
25-12-12 13:37:21.305 : ---6--> 00000116_021.png | 39.57dB
25-12-12 13:37:22.876 : ---7--> 00000165_006.png | 40.77dB
25-12-12 13:37:24.435 : ---8--> 00000179_006.png | 43.21dB
25-12-12 13:37:25.996 : ---9--> 00000181_050.png | 35.32dB
25-12-12 13:37:27.564 : --10--> 00000211_024.png | 37.91dB
25-12-12 13:37:29.153 : --11--> 00000211_037.png | 41.11dB
25-12-12 13:37:30.735 : --12--> 00000246_017.png | 41.54dB
25-12-12 13:37:32.315 : --13--> 00000248_009.png | 35.08dB
25-12-12 13:37:33.898 : --14--> 00000248_022.png | 39.47dB
25-12-12 13:37:35.487 : --15--> 00000248_026.png | 41.49dB
25-12-12 13:37:37.087 : --16--> 00000255_001.png | 33.62dB
25-12-12 13:37:38.668 : --17--> 00000279_000.png | 39.84dB
25-12-12 13:37:40.253 : --18--> 00000289_007.png | 39.48dB
25-12-12 13:37:41.833 : --19--> 00000331_000.png | 42.79dB
25-12-12 13:37:43.414 : --20--> 00000339_000.png | 38.90dB
25-12-12 13:37:44.995 : --21--> 00000360_005.png | 41.24dB
25-12-12 13:37:46.573 : --22--> 00000381_004.png | 40.11dB
25-12-12 13:37:48.160 : --23--> 00000398_005.png | 39.24dB
25-12-12 13:37:49.759 : --24--> 00000398_007.png | 32.78dB
25-12-12 13:37:51.339 : --25--> 00000402_006.png | 34.02dB
25-12-12 13:37:52.921 : --26--> 00000417_002.png | 40.20dB
25-12-12 13:37:54.502 : --27--> 00000437_000.png | 38.91dB
25-12-12 13:37:56.101 : --28--> 00000440_000.png | 39.58dB
25-12-12 13:37:57.690 : --29--> 00000443_004.png | 33.66dB
25-12-12 13:37:59.300 : --30--> 00000446_000.png | 40.37dB
25-12-12 13:38:00.875 : --31--> 00000459_045.png | 32.50dB
25-12-12 13:38:02.453 : --32--> 00000468_006.png | 35.07dB
25-12-12 13:38:04.026 : --33--> 00000468_037.png | 39.91dB
25-12-12 13:38:05.606 : --34--> 00000468_047.png | 37.88dB
25-12-12 13:38:07.173 : --35--> 00000481_000.png | 41.50dB
25-12-12 13:38:08.737 : --36--> 00000491_009.png | 41.33dB
25-12-12 13:38:10.302 : --37--> 00000491_011.png | 40.35dB
25-12-12 13:38:11.887 : --38--> 00000491_014.png | 37.79dB
25-12-12 13:38:13.469 : --39--> 00000494_007.png | 37.52dB
25-12-12 13:38:15.056 : --40--> 00000500_006.png | 39.51dB
25-12-12 13:38:16.609 : --41--> 00000506_022.png | 36.18dB
25-12-12 13:38:18.174 : --42--> 00000521_000.png | 40.81dB
25-12-12 13:38:19.748 : --43--> 00000526_001.png | 40.02dB
25-12-12 13:38:21.347 : --44--> 00000533_003.png | 38.13dB
25-12-12 13:38:22.932 : --45--> 00000547_007.png | 39.42dB
25-12-12 13:38:24.512 : --46--> 00000556_003.png | 39.64dB
25-12-12 13:38:26.091 : --47--> 00000573_004.png | 33.84dB
25-12-12 13:38:27.653 : --48--> 00000591_008.png | 41.57dB
25-12-12 13:38:29.223 : --49--> 00000613_004.png | 35.43dB
25-12-12 13:38:30.801 : --50--> 00000623_001.png | 39.97dB
25-12-12 13:38:32.379 : --51--> 00000638_000.png | 40.00dB
25-12-12 13:38:33.940 : --52--> 00000659_001.png | 43.52dB
25-12-12 13:38:35.536 : --53--> 00000704_000.png | 41.09dB
25-12-12 13:38:37.149 : --54--> 00000720_000.png | 40.15dB
25-12-12 13:38:38.763 : --55--> 00000731_008.png | 39.84dB
25-12-12 13:38:40.375 : --56--> 00000743_002.png | 34.70dB
25-12-12 13:38:41.957 : --57--> 00000756_004.png | 38.90dB
25-12-12 13:38:43.534 : --58--> 00000766_010.png | 34.46dB
25-12-12 13:38:45.122 : --59--> 00000776_000.png | 37.20dB
25-12-12 13:38:46.702 : --60--> 00000777_000.png | 39.43dB
25-12-12 13:38:48.300 : --61--> 00000791_000.png | 42.88dB
25-12-12 13:38:49.881 : --62--> 00000798_027.png | 33.14dB
25-12-12 13:38:51.465 : --63--> 00000809_004.png | 39.67dB
25-12-12 13:38:53.043 : --64--> 00000827_003.png | 33.22dB
25-12-12 13:38:54.645 : --65--> 00000827_009.png | 36.04dB
25-12-12 13:38:56.248 : --66--> 00000830_002.png | 35.17dB
25-12-12 13:38:57.835 : --67--> 00000830_005.png | 44.28dB
25-12-12 13:38:59.413 : --68--> 00000853_001.png | 41.52dB
25-12-12 13:39:00.996 : --69--> 00000938_006.png | 35.20dB
25-12-12 13:39:02.592 : --70--> 00000949_000.png | 44.90dB
25-12-12 13:39:04.193 : --71--> 00001029_012.png | 40.44dB
25-12-12 13:39:05.772 : --72--> 00001031_003.png | 39.29dB
25-12-12 13:39:07.372 : --73--> 00001043_005.png | 40.36dB
25-12-12 13:39:08.974 : --74--> 00001075_013.png | 33.37dB
25-12-12 13:39:10.555 : --75--> 00001075_042.png | 41.03dB
25-12-12 13:39:12.122 : --76--> 00001086_000.png | 42.23dB
25-12-12 13:39:13.691 : --77--> 00001088_000.png | 39.45dB
25-12-12 13:39:15.277 : --78--> 00001093_012.png | 37.88dB
25-12-12 13:39:16.884 : --79--> 00001094_002.png | 37.84dB
25-12-12 13:39:18.486 : --80--> 00001110_001.png | 42.73dB
25-12-12 13:39:20.086 : --81--> 00001148_001.png | 40.61dB
25-12-12 13:39:21.646 : --82--> 00001157_005.png | 37.41dB
25-12-12 13:39:23.215 : --83--> 00001170_009.png | 45.52dB
25-12-12 13:39:24.805 : --84--> 00001170_037.png | 38.51dB
25-12-12 13:39:26.373 : --85--> 00001182_011.png | 42.40dB
25-12-12 13:39:27.921 : --86--> 00001187_000.png | 38.39dB
25-12-12 13:39:29.510 : --87--> 00001192_000.png | 40.77dB
25-12-12 13:39:31.119 : --88--> 00001194_004.png | 39.74dB
25-12-12 13:39:32.702 : --89--> 00001210_000.png | 38.19dB
25-12-12 13:39:34.279 : --90--> 00001236_000.png | 39.54dB
25-12-12 13:39:35.853 : --91--> 00001247_004.png | 44.02dB
25-12-12 13:39:37.440 : --92--> 00001250_010.png | 42.41dB
25-12-12 13:39:39.014 : --93--> 00001268_004.png | 45.24dB
25-12-12 13:39:40.593 : --94--> 00001278_011.png | 32.78dB
25-12-12 13:39:42.168 : --95--> 00001285_003.png | 35.12dB
25-12-12 13:39:43.756 : --96--> 00001294_000.png | 38.75dB
25-12-12 13:39:45.323 : --97--> 00001301_024.png | 34.01dB
25-12-12 13:39:46.893 : --98--> 00001304_006.png | 40.19dB
25-12-12 13:39:48.463 : --99--> 00001324_000.png | 41.51dB
25-12-12 13:39:50.036 : -100--> 00001330_004.png | 37.82dB
25-12-12 13:39:50.398 : <epoch: 11, iter:   9,500, Average PSNR : 38.94dB

25-12-12 13:40:11.037 : <epoch: 11, iter:   9,550, lr:5.000e-05> G_loss: 6.724e-03 
25-12-12 13:40:31.671 : <epoch: 11, iter:   9,600, lr:5.000e-05> G_loss: 5.705e-03 
25-12-12 13:40:52.111 : <epoch: 11, iter:   9,650, lr:5.000e-05> G_loss: 5.661e-03 
25-12-12 13:41:17.592 : <epoch: 12, iter:   9,700, lr:5.000e-05> G_loss: 7.274e-03 
25-12-12 13:41:38.424 : <epoch: 12, iter:   9,750, lr:5.000e-05> G_loss: 6.537e-03 
25-12-12 13:41:59.355 : <epoch: 12, iter:   9,800, lr:5.000e-05> G_loss: 5.683e-03 
25-12-12 13:42:19.912 : <epoch: 12, iter:   9,850, lr:5.000e-05> G_loss: 7.122e-03 
25-12-12 13:42:40.303 : <epoch: 12, iter:   9,900, lr:5.000e-05> G_loss: 7.943e-03 
25-12-12 13:43:00.895 : <epoch: 12, iter:   9,950, lr:5.000e-05> G_loss: 6.095e-03 
25-12-12 13:43:21.657 : <epoch: 12, iter:  10,000, lr:1.250e-05> G_loss: 3.746e-03 
25-12-12 13:43:21.657 : Saving the model.
25-12-12 13:43:25.535 : ---1--> 00000033_000.png | 40.04dB
25-12-12 13:43:27.144 : ---2--> 00000042_006.png | 35.00dB
25-12-12 13:43:28.736 : ---3--> 00000054_004.png | 44.28dB
25-12-12 13:43:30.295 : ---4--> 00000061_007.png | 33.49dB
25-12-12 13:43:31.898 : ---5--> 00000103_005.png | 39.90dB
25-12-12 13:43:33.489 : ---6--> 00000116_021.png | 39.70dB
25-12-12 13:43:35.094 : ---7--> 00000165_006.png | 41.28dB
25-12-12 13:43:36.673 : ---8--> 00000179_006.png | 43.39dB
25-12-12 13:43:38.267 : ---9--> 00000181_050.png | 35.40dB
25-12-12 13:43:39.852 : --10--> 00000211_024.png | 37.98dB
25-12-12 13:43:41.422 : --11--> 00000211_037.png | 41.23dB
25-12-12 13:43:42.990 : --12--> 00000246_017.png | 41.57dB
25-12-12 13:43:44.566 : --13--> 00000248_009.png | 35.11dB
25-12-12 13:43:46.150 : --14--> 00000248_022.png | 39.55dB
25-12-12 13:43:47.733 : --15--> 00000248_026.png | 41.54dB
25-12-12 13:43:49.335 : --16--> 00000255_001.png | 33.74dB
25-12-12 13:43:50.952 : --17--> 00000279_000.png | 39.91dB
25-12-12 13:43:52.542 : --18--> 00000289_007.png | 39.51dB
25-12-12 13:43:54.123 : --19--> 00000331_000.png | 42.90dB
25-12-12 13:43:55.728 : --20--> 00000339_000.png | 38.95dB
25-12-12 13:43:57.321 : --21--> 00000360_005.png | 41.32dB
25-12-12 13:43:58.903 : --22--> 00000381_004.png | 40.15dB
25-12-12 13:44:00.505 : --23--> 00000398_005.png | 39.31dB
25-12-12 13:44:02.088 : --24--> 00000398_007.png | 33.02dB
25-12-12 13:44:03.663 : --25--> 00000402_006.png | 34.09dB
25-12-12 13:44:05.278 : --26--> 00000417_002.png | 40.27dB
25-12-12 13:44:06.866 : --27--> 00000437_000.png | 38.96dB
25-12-12 13:44:08.477 : --28--> 00000440_000.png | 39.64dB
25-12-12 13:44:10.081 : --29--> 00000443_004.png | 33.67dB
25-12-12 13:44:11.709 : --30--> 00000446_000.png | 40.44dB
25-12-12 13:44:13.324 : --31--> 00000459_045.png | 32.68dB
25-12-12 13:44:14.925 : --32--> 00000468_006.png | 35.20dB
25-12-12 13:44:16.526 : --33--> 00000468_037.png | 40.01dB
25-12-12 13:44:18.143 : --34--> 00000468_047.png | 38.06dB
25-12-12 13:44:19.759 : --35--> 00000481_000.png | 41.26dB
25-12-12 13:44:21.356 : --36--> 00000491_009.png | 41.36dB
25-12-12 13:44:22.953 : --37--> 00000491_011.png | 40.41dB
25-12-12 13:44:24.572 : --38--> 00000491_014.png | 37.98dB
25-12-12 13:44:26.188 : --39--> 00000494_007.png | 37.60dB
25-12-12 13:44:27.788 : --40--> 00000500_006.png | 39.58dB
25-12-12 13:44:29.385 : --41--> 00000506_022.png | 36.25dB
25-12-12 13:44:31.002 : --42--> 00000521_000.png | 40.89dB
25-12-12 13:44:32.609 : --43--> 00000526_001.png | 40.12dB
25-12-12 13:44:34.215 : --44--> 00000533_003.png | 38.21dB
25-12-12 13:44:35.794 : --45--> 00000547_007.png | 39.49dB
25-12-12 13:44:37.391 : --46--> 00000556_003.png | 39.74dB
25-12-12 13:44:38.998 : --47--> 00000573_004.png | 33.96dB
25-12-12 13:44:40.591 : --48--> 00000591_008.png | 41.65dB
25-12-12 13:44:42.194 : --49--> 00000613_004.png | 35.43dB
25-12-12 13:44:43.799 : --50--> 00000623_001.png | 40.07dB
25-12-12 13:44:45.410 : --51--> 00000638_000.png | 40.03dB
25-12-12 13:44:47.013 : --52--> 00000659_001.png | 43.61dB
25-12-12 13:44:48.608 : --53--> 00000704_000.png | 41.16dB
25-12-12 13:44:50.183 : --54--> 00000720_000.png | 40.19dB
25-12-12 13:44:51.739 : --55--> 00000731_008.png | 39.87dB
25-12-12 13:44:53.338 : --56--> 00000743_002.png | 34.66dB
25-12-12 13:44:54.941 : --57--> 00000756_004.png | 39.01dB
25-12-12 13:44:56.547 : --58--> 00000766_010.png | 34.52dB
25-12-12 13:44:58.155 : --59--> 00000776_000.png | 37.44dB
25-12-12 13:44:59.757 : --60--> 00000777_000.png | 39.32dB
25-12-12 13:45:01.353 : --61--> 00000791_000.png | 43.00dB
25-12-12 13:45:02.945 : --62--> 00000798_027.png | 33.16dB
25-12-12 13:45:04.564 : --63--> 00000809_004.png | 39.72dB
25-12-12 13:45:06.162 : --64--> 00000827_003.png | 33.27dB
25-12-12 13:45:07.739 : --65--> 00000827_009.png | 36.12dB
25-12-12 13:45:09.343 : --66--> 00000830_002.png | 35.25dB
25-12-12 13:45:10.943 : --67--> 00000830_005.png | 44.30dB
25-12-12 13:45:12.518 : --68--> 00000853_001.png | 41.68dB
25-12-12 13:45:14.101 : --69--> 00000938_006.png | 35.35dB
25-12-12 13:45:15.675 : --70--> 00000949_000.png | 45.09dB
25-12-12 13:45:17.242 : --71--> 00001029_012.png | 40.51dB
25-12-12 13:45:18.834 : --72--> 00001031_003.png | 39.37dB
25-12-12 13:45:20.413 : --73--> 00001043_005.png | 40.46dB
25-12-12 13:45:21.987 : --74--> 00001075_013.png | 33.43dB
25-12-12 13:45:23.575 : --75--> 00001075_042.png | 41.36dB
25-12-12 13:45:25.145 : --76--> 00001086_000.png | 42.37dB
25-12-12 13:45:26.734 : --77--> 00001088_000.png | 39.51dB
25-12-12 13:45:28.318 : --78--> 00001093_012.png | 37.92dB
25-12-12 13:45:29.894 : --79--> 00001094_002.png | 37.96dB
25-12-12 13:45:31.481 : --80--> 00001110_001.png | 42.84dB
25-12-12 13:45:33.080 : --81--> 00001148_001.png | 40.66dB
25-12-12 13:45:34.662 : --82--> 00001157_005.png | 37.41dB
25-12-12 13:45:36.256 : --83--> 00001170_009.png | 45.74dB
25-12-12 13:45:37.868 : --84--> 00001170_037.png | 38.56dB
25-12-12 13:45:39.487 : --85--> 00001182_011.png | 42.50dB
25-12-12 13:45:41.100 : --86--> 00001187_000.png | 38.57dB
25-12-12 13:45:42.686 : --87--> 00001192_000.png | 40.85dB
25-12-12 13:45:44.266 : --88--> 00001194_004.png | 39.87dB
25-12-12 13:45:45.853 : --89--> 00001210_000.png | 38.18dB
25-12-12 13:45:47.451 : --90--> 00001236_000.png | 39.66dB
25-12-12 13:45:49.024 : --91--> 00001247_004.png | 44.20dB
25-12-12 13:45:50.609 : --92--> 00001250_010.png | 42.53dB
25-12-12 13:45:52.181 : --93--> 00001268_004.png | 45.38dB
25-12-12 13:45:53.786 : --94--> 00001278_011.png | 32.82dB
25-12-12 13:45:55.382 : --95--> 00001285_003.png | 35.12dB
25-12-12 13:45:56.984 : --96--> 00001294_000.png | 38.87dB
25-12-12 13:45:58.553 : --97--> 00001301_024.png | 34.09dB
25-12-12 13:46:00.146 : --98--> 00001304_006.png | 40.29dB
25-12-12 13:46:01.723 : --99--> 00001324_000.png | 41.64dB
25-12-12 13:46:03.300 : -100--> 00001330_004.png | 37.86dB
25-12-12 13:46:03.691 : <epoch: 12, iter:  10,000, Average PSNR : 39.03dB

25-12-12 13:46:24.254 : <epoch: 12, iter:  10,050, lr:2.500e-05> G_loss: 4.940e-03 
25-12-12 13:46:44.775 : <epoch: 12, iter:  10,100, lr:2.500e-05> G_loss: 5.318e-03 
25-12-12 13:47:05.357 : <epoch: 12, iter:  10,150, lr:2.500e-05> G_loss: 5.777e-03 
25-12-12 13:47:26.133 : <epoch: 12, iter:  10,200, lr:2.500e-05> G_loss: 5.303e-03 
25-12-12 13:47:46.794 : <epoch: 12, iter:  10,250, lr:2.500e-05> G_loss: 5.248e-03 
25-12-12 13:48:07.374 : <epoch: 12, iter:  10,300, lr:2.500e-05> G_loss: 6.022e-03 
25-12-12 13:48:28.025 : <epoch: 12, iter:  10,350, lr:2.500e-05> G_loss: 4.923e-03 
25-12-12 13:48:48.675 : <epoch: 12, iter:  10,400, lr:2.500e-05> G_loss: 6.671e-03 
25-12-12 13:49:09.222 : <epoch: 12, iter:  10,450, lr:2.500e-05> G_loss: 7.822e-03 
25-12-12 13:49:34.729 : <epoch: 13, iter:  10,500, lr:2.500e-05> G_loss: 5.845e-03 
25-12-12 13:49:34.730 : Saving the model.
25-12-12 13:49:38.729 : ---1--> 00000033_000.png | 39.84dB
25-12-12 13:49:40.352 : ---2--> 00000042_006.png | 34.92dB
25-12-12 13:49:41.962 : ---3--> 00000054_004.png | 43.95dB
25-12-12 13:49:43.564 : ---4--> 00000061_007.png | 33.43dB
25-12-12 13:49:45.223 : ---5--> 00000103_005.png | 39.75dB
25-12-12 13:49:46.847 : ---6--> 00000116_021.png | 39.58dB
25-12-12 13:49:48.464 : ---7--> 00000165_006.png | 40.90dB
25-12-12 13:49:50.077 : ---8--> 00000179_006.png | 43.18dB
25-12-12 13:49:51.694 : ---9--> 00000181_050.png | 35.33dB
25-12-12 13:49:53.275 : --10--> 00000211_024.png | 37.89dB
25-12-12 13:49:54.891 : --11--> 00000211_037.png | 41.08dB
25-12-12 13:49:56.495 : --12--> 00000246_017.png | 41.31dB
25-12-12 13:49:58.099 : --13--> 00000248_009.png | 35.06dB
25-12-12 13:49:59.750 : --14--> 00000248_022.png | 39.35dB
25-12-12 13:50:01.414 : --15--> 00000248_026.png | 41.42dB
25-12-12 13:50:03.021 : --16--> 00000255_001.png | 33.66dB
25-12-12 13:50:04.645 : --17--> 00000279_000.png | 39.70dB
25-12-12 13:50:06.261 : --18--> 00000289_007.png | 39.43dB
25-12-12 13:50:07.900 : --19--> 00000331_000.png | 42.78dB
25-12-12 13:50:09.505 : --20--> 00000339_000.png | 38.86dB
25-12-12 13:50:11.144 : --21--> 00000360_005.png | 41.17dB
25-12-12 13:50:12.748 : --22--> 00000381_004.png | 39.97dB
25-12-12 13:50:14.325 : --23--> 00000398_005.png | 39.21dB
25-12-12 13:50:15.914 : --24--> 00000398_007.png | 33.02dB
25-12-12 13:50:17.482 : --25--> 00000402_006.png | 34.02dB
25-12-12 13:50:19.049 : --26--> 00000417_002.png | 40.15dB
25-12-12 13:50:20.623 : --27--> 00000437_000.png | 38.87dB
25-12-12 13:50:22.226 : --28--> 00000440_000.png | 39.53dB
25-12-12 13:50:23.880 : --29--> 00000443_004.png | 33.62dB
25-12-12 13:50:25.477 : --30--> 00000446_000.png | 40.32dB
25-12-12 13:50:27.059 : --31--> 00000459_045.png | 32.52dB
25-12-12 13:50:28.645 : --32--> 00000468_006.png | 35.13dB
25-12-12 13:50:30.246 : --33--> 00000468_037.png | 39.75dB
25-12-12 13:50:31.875 : --34--> 00000468_047.png | 37.99dB
25-12-12 13:50:33.435 : --35--> 00000481_000.png | 40.34dB
25-12-12 13:50:35.014 : --36--> 00000491_009.png | 41.11dB
25-12-12 13:50:36.612 : --37--> 00000491_011.png | 40.25dB
25-12-12 13:50:38.191 : --38--> 00000491_014.png | 37.61dB
25-12-12 13:50:39.771 : --39--> 00000494_007.png | 37.53dB
25-12-12 13:50:41.343 : --40--> 00000500_006.png | 39.47dB
25-12-12 13:50:42.917 : --41--> 00000506_022.png | 36.16dB
25-12-12 13:50:44.498 : --42--> 00000521_000.png | 40.79dB
25-12-12 13:50:46.099 : --43--> 00000526_001.png | 39.90dB
25-12-12 13:50:47.726 : --44--> 00000533_003.png | 38.10dB
25-12-12 13:50:49.311 : --45--> 00000547_007.png | 39.38dB
25-12-12 13:50:50.899 : --46--> 00000556_003.png | 39.63dB
25-12-12 13:50:52.487 : --47--> 00000573_004.png | 33.89dB
25-12-12 13:50:54.062 : --48--> 00000591_008.png | 41.38dB
25-12-12 13:50:55.666 : --49--> 00000613_004.png | 35.53dB
25-12-12 13:50:57.282 : --50--> 00000623_001.png | 39.86dB
25-12-12 13:50:58.857 : --51--> 00000638_000.png | 39.90dB
25-12-12 13:51:00.438 : --52--> 00000659_001.png | 43.47dB
25-12-12 13:51:02.056 : --53--> 00000704_000.png | 41.01dB
25-12-12 13:51:03.634 : --54--> 00000720_000.png | 40.26dB
25-12-12 13:51:05.217 : --55--> 00000731_008.png | 39.73dB
25-12-12 13:51:06.806 : --56--> 00000743_002.png | 34.67dB
25-12-12 13:51:08.408 : --57--> 00000756_004.png | 38.58dB
25-12-12 13:51:10.020 : --58--> 00000766_010.png | 34.44dB
25-12-12 13:51:11.610 : --59--> 00000776_000.png | 36.82dB
25-12-12 13:51:13.187 : --60--> 00000777_000.png | 39.13dB
25-12-12 13:51:14.774 : --61--> 00000791_000.png | 42.81dB
25-12-12 13:51:16.367 : --62--> 00000798_027.png | 33.07dB
25-12-12 13:51:17.955 : --63--> 00000809_004.png | 39.63dB
25-12-12 13:51:19.531 : --64--> 00000827_003.png | 33.24dB
25-12-12 13:51:21.147 : --65--> 00000827_009.png | 36.03dB
25-12-12 13:51:22.727 : --66--> 00000830_002.png | 35.25dB
25-12-12 13:51:24.321 : --67--> 00000830_005.png | 44.23dB
25-12-12 13:51:25.916 : --68--> 00000853_001.png | 41.38dB
25-12-12 13:51:27.538 : --69--> 00000938_006.png | 35.26dB
25-12-12 13:51:29.151 : --70--> 00000949_000.png | 44.89dB
25-12-12 13:51:30.768 : --71--> 00001029_012.png | 40.35dB
25-12-12 13:51:32.367 : --72--> 00001031_003.png | 39.23dB
25-12-12 13:51:33.980 : --73--> 00001043_005.png | 40.37dB
25-12-12 13:51:35.562 : --74--> 00001075_013.png | 33.39dB
25-12-12 13:51:37.169 : --75--> 00001075_042.png | 41.07dB
25-12-12 13:51:38.772 : --76--> 00001086_000.png | 42.21dB
25-12-12 13:51:40.380 : --77--> 00001088_000.png | 39.37dB
25-12-12 13:51:41.969 : --78--> 00001093_012.png | 37.86dB
25-12-12 13:51:43.537 : --79--> 00001094_002.png | 37.77dB
25-12-12 13:51:45.116 : --80--> 00001110_001.png | 42.71dB
25-12-12 13:51:46.695 : --81--> 00001148_001.png | 40.55dB
25-12-12 13:51:48.276 : --82--> 00001157_005.png | 36.86dB
25-12-12 13:51:49.870 : --83--> 00001170_009.png | 45.50dB
25-12-12 13:51:51.493 : --84--> 00001170_037.png | 38.32dB
25-12-12 13:51:53.131 : --85--> 00001182_011.png | 42.34dB
25-12-12 13:51:54.729 : --86--> 00001187_000.png | 38.35dB
25-12-12 13:51:56.331 : --87--> 00001192_000.png | 40.72dB
25-12-12 13:51:57.907 : --88--> 00001194_004.png | 39.65dB
25-12-12 13:51:59.497 : --89--> 00001210_000.png | 38.05dB
25-12-12 13:52:01.112 : --90--> 00001236_000.png | 39.44dB
25-12-12 13:52:02.746 : --91--> 00001247_004.png | 44.01dB
25-12-12 13:52:04.352 : --92--> 00001250_010.png | 42.40dB
25-12-12 13:52:05.964 : --93--> 00001268_004.png | 45.24dB
25-12-12 13:52:07.554 : --94--> 00001278_011.png | 32.74dB
25-12-12 13:52:09.148 : --95--> 00001285_003.png | 35.04dB
25-12-12 13:52:10.733 : --96--> 00001294_000.png | 38.73dB
25-12-12 13:52:12.324 : --97--> 00001301_024.png | 34.00dB
25-12-12 13:52:13.939 : --98--> 00001304_006.png | 40.11dB
25-12-12 13:52:15.519 : --99--> 00001324_000.png | 41.51dB
25-12-12 13:52:17.107 : -100--> 00001330_004.png | 37.84dB
25-12-12 13:52:17.470 : <epoch: 13, iter:  10,500, Average PSNR : 38.87dB

25-12-12 13:52:38.132 : <epoch: 13, iter:  10,550, lr:2.500e-05> G_loss: 7.717e-03 
25-12-12 13:52:58.799 : <epoch: 13, iter:  10,600, lr:2.500e-05> G_loss: 5.468e-03 
25-12-12 13:53:19.411 : <epoch: 13, iter:  10,650, lr:2.500e-05> G_loss: 5.839e-03 
25-12-12 13:53:39.926 : <epoch: 13, iter:  10,700, lr:2.500e-05> G_loss: 4.552e-03 
25-12-12 13:54:00.525 : <epoch: 13, iter:  10,750, lr:2.500e-05> G_loss: 4.938e-03 
25-12-12 13:54:21.077 : <epoch: 13, iter:  10,800, lr:2.500e-05> G_loss: 5.431e-03 
25-12-12 13:54:41.733 : <epoch: 13, iter:  10,850, lr:2.500e-05> G_loss: 3.460e-03 
25-12-12 13:55:02.418 : <epoch: 13, iter:  10,900, lr:2.500e-05> G_loss: 7.183e-03 
25-12-12 13:55:22.989 : <epoch: 13, iter:  10,950, lr:2.500e-05> G_loss: 4.948e-03 
25-12-12 13:55:43.542 : <epoch: 13, iter:  11,000, lr:2.500e-05> G_loss: 7.940e-03 
25-12-12 13:55:43.542 : Saving the model.
25-12-12 13:55:47.405 : ---1--> 00000033_000.png | 39.99dB
25-12-12 13:55:48.972 : ---2--> 00000042_006.png | 34.95dB
25-12-12 13:55:50.527 : ---3--> 00000054_004.png | 43.85dB
25-12-12 13:55:52.089 : ---4--> 00000061_007.png | 33.44dB
25-12-12 13:55:53.653 : ---5--> 00000103_005.png | 39.85dB
25-12-12 13:55:55.244 : ---6--> 00000116_021.png | 39.60dB
25-12-12 13:55:56.843 : ---7--> 00000165_006.png | 41.00dB
25-12-12 13:55:58.438 : ---8--> 00000179_006.png | 43.32dB
25-12-12 13:56:00.017 : ---9--> 00000181_050.png | 35.35dB
25-12-12 13:56:01.597 : --10--> 00000211_024.png | 38.00dB
25-12-12 13:56:03.150 : --11--> 00000211_037.png | 41.15dB
25-12-12 13:56:04.715 : --12--> 00000246_017.png | 41.34dB
25-12-12 13:56:06.291 : --13--> 00000248_009.png | 35.07dB
25-12-12 13:56:07.871 : --14--> 00000248_022.png | 39.52dB
25-12-12 13:56:09.447 : --15--> 00000248_026.png | 41.47dB
25-12-12 13:56:11.066 : --16--> 00000255_001.png | 33.73dB
25-12-12 13:56:12.672 : --17--> 00000279_000.png | 39.82dB
25-12-12 13:56:14.264 : --18--> 00000289_007.png | 39.51dB
25-12-12 13:56:15.862 : --19--> 00000331_000.png | 42.65dB
25-12-12 13:56:17.446 : --20--> 00000339_000.png | 38.99dB
25-12-12 13:56:19.031 : --21--> 00000360_005.png | 41.19dB
25-12-12 13:56:20.645 : --22--> 00000381_004.png | 40.11dB
25-12-12 13:56:22.242 : --23--> 00000398_005.png | 39.26dB
25-12-12 13:56:23.815 : --24--> 00000398_007.png | 33.08dB
25-12-12 13:56:25.395 : --25--> 00000402_006.png | 34.05dB
25-12-12 13:56:26.979 : --26--> 00000417_002.png | 40.29dB
25-12-12 13:56:28.561 : --27--> 00000437_000.png | 38.96dB
25-12-12 13:56:30.139 : --28--> 00000440_000.png | 39.61dB
25-12-12 13:56:31.733 : --29--> 00000443_004.png | 33.63dB
25-12-12 13:56:33.316 : --30--> 00000446_000.png | 40.41dB
25-12-12 13:56:34.899 : --31--> 00000459_045.png | 32.54dB
25-12-12 13:56:36.477 : --32--> 00000468_006.png | 35.20dB
25-12-12 13:56:38.051 : --33--> 00000468_037.png | 39.97dB
25-12-12 13:56:39.634 : --34--> 00000468_047.png | 38.02dB
25-12-12 13:56:41.233 : --35--> 00000481_000.png | 40.44dB
25-12-12 13:56:42.804 : --36--> 00000491_009.png | 41.35dB
25-12-12 13:56:44.381 : --37--> 00000491_011.png | 40.47dB
25-12-12 13:56:45.971 : --38--> 00000491_014.png | 37.72dB
25-12-12 13:56:47.573 : --39--> 00000494_007.png | 37.61dB
25-12-12 13:56:49.162 : --40--> 00000500_006.png | 39.53dB
25-12-12 13:56:50.730 : --41--> 00000506_022.png | 36.25dB
25-12-12 13:56:52.315 : --42--> 00000521_000.png | 40.77dB
25-12-12 13:56:53.869 : --43--> 00000526_001.png | 40.14dB
25-12-12 13:56:55.447 : --44--> 00000533_003.png | 38.17dB
25-12-12 13:56:57.022 : --45--> 00000547_007.png | 39.45dB
25-12-12 13:56:58.615 : --46--> 00000556_003.png | 39.77dB
25-12-12 13:57:00.190 : --47--> 00000573_004.png | 33.93dB
25-12-12 13:57:01.777 : --48--> 00000591_008.png | 41.56dB
25-12-12 13:57:03.372 : --49--> 00000613_004.png | 35.51dB
25-12-12 13:57:04.970 : --50--> 00000623_001.png | 40.07dB
25-12-12 13:57:06.546 : --51--> 00000638_000.png | 40.03dB
25-12-12 13:57:08.104 : --52--> 00000659_001.png | 43.34dB
25-12-12 13:57:09.718 : --53--> 00000704_000.png | 41.02dB
25-12-12 13:57:11.302 : --54--> 00000720_000.png | 40.29dB
25-12-12 13:57:12.862 : --55--> 00000731_008.png | 39.85dB
25-12-12 13:57:14.441 : --56--> 00000743_002.png | 34.73dB
25-12-12 13:57:16.018 : --57--> 00000756_004.png | 38.48dB
25-12-12 13:57:17.589 : --58--> 00000766_010.png | 34.47dB
25-12-12 13:57:19.190 : --59--> 00000776_000.png | 36.68dB
25-12-12 13:57:20.795 : --60--> 00000777_000.png | 39.13dB
25-12-12 13:57:22.394 : --61--> 00000791_000.png | 42.74dB
25-12-12 13:57:23.996 : --62--> 00000798_027.png | 33.10dB
25-12-12 13:57:25.594 : --63--> 00000809_004.png | 39.72dB
25-12-12 13:57:27.190 : --64--> 00000827_003.png | 33.25dB
25-12-12 13:57:28.788 : --65--> 00000827_009.png | 36.13dB
25-12-12 13:57:30.368 : --66--> 00000830_002.png | 35.31dB
25-12-12 13:57:31.952 : --67--> 00000830_005.png | 44.28dB
25-12-12 13:57:33.544 : --68--> 00000853_001.png | 41.46dB
25-12-12 13:57:35.144 : --69--> 00000938_006.png | 35.28dB
25-12-12 13:57:36.741 : --70--> 00000949_000.png | 44.82dB
25-12-12 13:57:38.318 : --71--> 00001029_012.png | 40.50dB
25-12-12 13:57:39.920 : --72--> 00001031_003.png | 39.27dB
25-12-12 13:57:41.518 : --73--> 00001043_005.png | 40.42dB
25-12-12 13:57:43.118 : --74--> 00001075_013.png | 33.39dB
25-12-12 13:57:44.718 : --75--> 00001075_042.png | 41.11dB
25-12-12 13:57:46.309 : --76--> 00001086_000.png | 42.33dB
25-12-12 13:57:47.876 : --77--> 00001088_000.png | 39.44dB
25-12-12 13:57:49.478 : --78--> 00001093_012.png | 37.95dB
25-12-12 13:57:51.096 : --79--> 00001094_002.png | 37.83dB
25-12-12 13:57:52.702 : --80--> 00001110_001.png | 42.56dB
25-12-12 13:57:54.286 : --81--> 00001148_001.png | 40.59dB
25-12-12 13:57:55.886 : --82--> 00001157_005.png | 36.92dB
25-12-12 13:57:57.482 : --83--> 00001170_009.png | 45.40dB
25-12-12 13:57:59.068 : --84--> 00001170_037.png | 38.39dB
25-12-12 13:58:00.648 : --85--> 00001182_011.png | 42.28dB
25-12-12 13:58:02.228 : --86--> 00001187_000.png | 38.52dB
25-12-12 13:58:03.815 : --87--> 00001192_000.png | 40.79dB
25-12-12 13:58:05.391 : --88--> 00001194_004.png | 39.85dB
25-12-12 13:58:06.974 : --89--> 00001210_000.png | 38.05dB
25-12-12 13:58:08.570 : --90--> 00001236_000.png | 39.62dB
25-12-12 13:58:10.148 : --91--> 00001247_004.png | 43.93dB
25-12-12 13:58:11.727 : --92--> 00001250_010.png | 42.44dB
25-12-12 13:58:13.299 : --93--> 00001268_004.png | 45.11dB
25-12-12 13:58:14.848 : --94--> 00001278_011.png | 32.77dB
25-12-12 13:58:16.399 : --95--> 00001285_003.png | 35.09dB
25-12-12 13:58:17.957 : --96--> 00001294_000.png | 38.86dB
25-12-12 13:58:19.510 : --97--> 00001301_024.png | 34.02dB
25-12-12 13:58:21.086 : --98--> 00001304_006.png | 40.27dB
25-12-12 13:58:22.634 : --99--> 00001324_000.png | 41.47dB
25-12-12 13:58:24.177 : -100--> 00001330_004.png | 37.90dB
25-12-12 13:58:24.528 : <epoch: 13, iter:  11,000, Average PSNR : 38.93dB

25-12-12 13:58:45.146 : <epoch: 13, iter:  11,050, lr:2.500e-05> G_loss: 6.812e-03 
25-12-12 13:59:05.930 : <epoch: 13, iter:  11,100, lr:2.500e-05> G_loss: 7.351e-03 
25-12-12 13:59:26.574 : <epoch: 13, iter:  11,150, lr:2.500e-05> G_loss: 3.591e-03 
25-12-12 13:59:47.063 : <epoch: 13, iter:  11,200, lr:2.500e-05> G_loss: 5.508e-03 
25-12-12 14:00:12.607 : <epoch: 14, iter:  11,250, lr:2.500e-05> G_loss: 5.567e-03 
25-12-12 14:00:33.528 : <epoch: 14, iter:  11,300, lr:2.500e-05> G_loss: 4.931e-03 
25-12-12 14:00:54.302 : <epoch: 14, iter:  11,350, lr:2.500e-05> G_loss: 8.529e-03 
25-12-12 14:01:14.887 : <epoch: 14, iter:  11,400, lr:2.500e-05> G_loss: 7.035e-03 
25-12-12 14:01:35.368 : <epoch: 14, iter:  11,450, lr:2.500e-05> G_loss: 7.845e-03 
25-12-12 14:01:55.996 : <epoch: 14, iter:  11,500, lr:2.500e-05> G_loss: 4.249e-03 
25-12-12 14:01:55.996 : Saving the model.
25-12-12 14:01:59.999 : ---1--> 00000033_000.png | 39.83dB
25-12-12 14:02:01.565 : ---2--> 00000042_006.png | 34.95dB
25-12-12 14:02:03.136 : ---3--> 00000054_004.png | 44.37dB
25-12-12 14:02:04.689 : ---4--> 00000061_007.png | 33.50dB
25-12-12 14:02:06.252 : ---5--> 00000103_005.png | 39.73dB
25-12-12 14:02:07.823 : ---6--> 00000116_021.png | 39.66dB
25-12-12 14:02:09.409 : ---7--> 00000165_006.png | 41.27dB
25-12-12 14:02:10.981 : ---8--> 00000179_006.png | 43.12dB
25-12-12 14:02:12.561 : ---9--> 00000181_050.png | 35.35dB
25-12-12 14:02:14.144 : --10--> 00000211_024.png | 37.86dB
25-12-12 14:02:15.698 : --11--> 00000211_037.png | 41.04dB
25-12-12 14:02:17.263 : --12--> 00000246_017.png | 41.51dB
25-12-12 14:02:18.822 : --13--> 00000248_009.png | 35.09dB
25-12-12 14:02:20.407 : --14--> 00000248_022.png | 39.38dB
25-12-12 14:02:21.967 : --15--> 00000248_026.png | 41.50dB
25-12-12 14:02:23.548 : --16--> 00000255_001.png | 33.69dB
25-12-12 14:02:25.112 : --17--> 00000279_000.png | 39.74dB
25-12-12 14:02:26.688 : --18--> 00000289_007.png | 39.46dB
25-12-12 14:02:28.265 : --19--> 00000331_000.png | 42.97dB
25-12-12 14:02:29.832 : --20--> 00000339_000.png | 38.81dB
25-12-12 14:02:31.411 : --21--> 00000360_005.png | 41.27dB
25-12-12 14:02:32.995 : --22--> 00000381_004.png | 39.98dB
25-12-12 14:02:34.595 : --23--> 00000398_005.png | 39.18dB
25-12-12 14:02:36.191 : --24--> 00000398_007.png | 33.16dB
25-12-12 14:02:37.797 : --25--> 00000402_006.png | 34.06dB
25-12-12 14:02:39.380 : --26--> 00000417_002.png | 40.17dB
25-12-12 14:02:40.977 : --27--> 00000437_000.png | 38.77dB
25-12-12 14:02:42.574 : --28--> 00000440_000.png | 39.56dB
25-12-12 14:02:44.144 : --29--> 00000443_004.png | 33.67dB
25-12-12 14:02:45.710 : --30--> 00000446_000.png | 40.30dB
25-12-12 14:02:47.290 : --31--> 00000459_045.png | 32.61dB
25-12-12 14:02:48.868 : --32--> 00000468_006.png | 35.12dB
25-12-12 14:02:50.445 : --33--> 00000468_037.png | 39.72dB
25-12-12 14:02:52.019 : --34--> 00000468_047.png | 38.03dB
25-12-12 14:02:53.580 : --35--> 00000481_000.png | 41.95dB
25-12-12 14:02:55.155 : --36--> 00000491_009.png | 41.07dB
25-12-12 14:02:56.724 : --37--> 00000491_011.png | 40.20dB
25-12-12 14:02:58.315 : --38--> 00000491_014.png | 37.91dB
25-12-12 14:02:59.907 : --39--> 00000494_007.png | 37.51dB
25-12-12 14:03:01.464 : --40--> 00000500_006.png | 39.52dB
25-12-12 14:03:03.018 : --41--> 00000506_022.png | 36.14dB
25-12-12 14:03:04.574 : --42--> 00000521_000.png | 40.88dB
25-12-12 14:03:06.121 : --43--> 00000526_001.png | 39.87dB
25-12-12 14:03:07.678 : --44--> 00000533_003.png | 38.10dB
25-12-12 14:03:09.236 : --45--> 00000547_007.png | 39.40dB
25-12-12 14:03:10.796 : --46--> 00000556_003.png | 39.61dB
25-12-12 14:03:12.353 : --47--> 00000573_004.png | 33.93dB
25-12-12 14:03:13.897 : --48--> 00000591_008.png | 41.36dB
25-12-12 14:03:15.471 : --49--> 00000613_004.png | 35.54dB
25-12-12 14:03:17.031 : --50--> 00000623_001.png | 39.81dB
25-12-12 14:03:18.613 : --51--> 00000638_000.png | 39.91dB
25-12-12 14:03:20.187 : --52--> 00000659_001.png | 43.63dB
25-12-12 14:03:21.788 : --53--> 00000704_000.png | 41.08dB
25-12-12 14:03:23.371 : --54--> 00000720_000.png | 40.18dB
25-12-12 14:03:24.950 : --55--> 00000731_008.png | 39.75dB
25-12-12 14:03:26.530 : --56--> 00000743_002.png | 34.80dB
25-12-12 14:03:28.111 : --57--> 00000756_004.png | 39.45dB
25-12-12 14:03:29.726 : --58--> 00000766_010.png | 34.49dB
25-12-12 14:03:31.339 : --59--> 00000776_000.png | 37.05dB
25-12-12 14:03:32.921 : --60--> 00000777_000.png | 39.84dB
25-12-12 14:03:34.520 : --61--> 00000791_000.png | 42.95dB
25-12-12 14:03:36.119 : --62--> 00000798_027.png | 33.15dB
25-12-12 14:03:37.723 : --63--> 00000809_004.png | 39.67dB
25-12-12 14:03:39.326 : --64--> 00000827_003.png | 33.25dB
25-12-12 14:03:40.918 : --65--> 00000827_009.png | 36.00dB
25-12-12 14:03:42.478 : --66--> 00000830_002.png | 35.25dB
25-12-12 14:03:44.050 : --67--> 00000830_005.png | 44.14dB
25-12-12 14:03:45.626 : --68--> 00000853_001.png | 41.53dB
25-12-12 14:03:47.236 : --69--> 00000938_006.png | 35.31dB
25-12-12 14:03:48.818 : --70--> 00000949_000.png | 45.01dB
25-12-12 14:03:50.403 : --71--> 00001029_012.png | 40.37dB
25-12-12 14:03:51.978 : --72--> 00001031_003.png | 39.23dB
25-12-12 14:03:53.534 : --73--> 00001043_005.png | 40.34dB
25-12-12 14:03:55.120 : --74--> 00001075_013.png | 33.43dB
25-12-12 14:03:56.677 : --75--> 00001075_042.png | 41.27dB
25-12-12 14:03:58.243 : --76--> 00001086_000.png | 42.16dB
25-12-12 14:03:59.812 : --77--> 00001088_000.png | 39.37dB
25-12-12 14:04:01.391 : --78--> 00001093_012.png | 37.84dB
25-12-12 14:04:02.968 : --79--> 00001094_002.png | 37.98dB
25-12-12 14:04:04.566 : --80--> 00001110_001.png | 42.80dB
25-12-12 14:04:06.146 : --81--> 00001148_001.png | 40.63dB
25-12-12 14:04:07.739 : --82--> 00001157_005.png | 37.74dB
25-12-12 14:04:09.320 : --83--> 00001170_009.png | 45.63dB
25-12-12 14:04:10.909 : --84--> 00001170_037.png | 38.57dB
25-12-12 14:04:12.473 : --85--> 00001182_011.png | 42.48dB
25-12-12 14:04:14.021 : --86--> 00001187_000.png | 38.27dB
25-12-12 14:04:15.596 : --87--> 00001192_000.png | 40.74dB
25-12-12 14:04:17.151 : --88--> 00001194_004.png | 39.60dB
25-12-12 14:04:18.711 : --89--> 00001210_000.png | 38.21dB
25-12-12 14:04:20.286 : --90--> 00001236_000.png | 39.46dB
25-12-12 14:04:21.855 : --91--> 00001247_004.png | 44.27dB
25-12-12 14:04:23.408 : --92--> 00001250_010.png | 42.47dB
25-12-12 14:04:24.955 : --93--> 00001268_004.png | 45.31dB
25-12-12 14:04:26.515 : --94--> 00001278_011.png | 32.78dB
25-12-12 14:04:28.069 : --95--> 00001285_003.png | 35.11dB
25-12-12 14:04:29.645 : --96--> 00001294_000.png | 38.68dB
25-12-12 14:04:31.219 : --97--> 00001301_024.png | 34.04dB
25-12-12 14:04:32.794 : --98--> 00001304_006.png | 40.06dB
25-12-12 14:04:34.351 : --99--> 00001324_000.png | 41.65dB
25-12-12 14:04:35.917 : -100--> 00001330_004.png | 37.85dB
25-12-12 14:04:36.293 : <epoch: 14, iter:  11,500, Average PSNR : 38.96dB

25-12-12 14:04:57.007 : <epoch: 14, iter:  11,550, lr:2.500e-05> G_loss: 6.583e-03 
25-12-12 14:05:17.694 : <epoch: 14, iter:  11,600, lr:2.500e-05> G_loss: 6.260e-03 
25-12-12 14:05:38.271 : <epoch: 14, iter:  11,650, lr:2.500e-05> G_loss: 3.561e-03 
25-12-12 14:05:58.782 : <epoch: 14, iter:  11,700, lr:2.500e-05> G_loss: 5.222e-03 
25-12-12 14:06:19.384 : <epoch: 14, iter:  11,750, lr:2.500e-05> G_loss: 5.880e-03 
25-12-12 14:06:40.113 : <epoch: 14, iter:  11,800, lr:2.500e-05> G_loss: 5.042e-03 
25-12-12 14:07:00.808 : <epoch: 14, iter:  11,850, lr:2.500e-05> G_loss: 4.001e-03 
25-12-12 14:07:21.474 : <epoch: 14, iter:  11,900, lr:2.500e-05> G_loss: 5.613e-03 
25-12-12 14:07:42.172 : <epoch: 14, iter:  11,950, lr:2.500e-05> G_loss: 8.413e-03 
25-12-12 14:08:07.749 : <epoch: 15, iter:  12,000, lr:2.500e-05> G_loss: 5.712e-03 
25-12-12 14:08:07.750 : Saving the model.
25-12-12 14:08:11.708 : ---1--> 00000033_000.png | 40.02dB
25-12-12 14:08:13.290 : ---2--> 00000042_006.png | 34.99dB
25-12-12 14:08:14.878 : ---3--> 00000054_004.png | 43.79dB
25-12-12 14:08:16.461 : ---4--> 00000061_007.png | 33.49dB
25-12-12 14:08:18.039 : ---5--> 00000103_005.png | 39.87dB
25-12-12 14:08:19.775 : ---6--> 00000116_021.png | 39.74dB
25-12-12 14:08:21.379 : ---7--> 00000165_006.png | 40.76dB
25-12-12 14:08:23.133 : ---8--> 00000179_006.png | 43.39dB
25-12-12 14:08:24.735 : ---9--> 00000181_050.png | 35.39dB
25-12-12 14:08:26.338 : --10--> 00000211_024.png | 38.05dB
25-12-12 14:08:28.172 : --11--> 00000211_037.png | 41.21dB
25-12-12 14:08:29.783 : --12--> 00000246_017.png | 41.49dB
25-12-12 14:08:31.397 : --13--> 00000248_009.png | 35.12dB
25-12-12 14:08:33.133 : --14--> 00000248_022.png | 39.55dB
25-12-12 14:08:34.725 : --15--> 00000248_026.png | 41.48dB
25-12-12 14:08:36.347 : --16--> 00000255_001.png | 33.82dB
25-12-12 14:08:37.949 : --17--> 00000279_000.png | 39.89dB
25-12-12 14:08:39.548 : --18--> 00000289_007.png | 39.54dB
25-12-12 14:08:41.441 : --19--> 00000331_000.png | 42.75dB
25-12-12 14:08:43.047 : --20--> 00000339_000.png | 39.00dB
25-12-12 14:08:45.245 : --21--> 00000360_005.png | 41.23dB
25-12-12 14:08:46.950 : --22--> 00000381_004.png | 40.13dB
25-12-12 14:08:48.674 : --23--> 00000398_005.png | 39.25dB
25-12-12 14:08:50.281 : --24--> 00000398_007.png | 33.09dB
25-12-12 14:08:51.904 : --25--> 00000402_006.png | 34.09dB
25-12-12 14:08:53.608 : --26--> 00000417_002.png | 40.33dB
25-12-12 14:08:55.220 : --27--> 00000437_000.png | 38.96dB
25-12-12 14:08:56.913 : --28--> 00000440_000.png | 39.64dB
25-12-12 14:08:58.513 : --29--> 00000443_004.png | 33.66dB
25-12-12 14:09:00.097 : --30--> 00000446_000.png | 40.41dB
25-12-12 14:09:01.835 : --31--> 00000459_045.png | 32.59dB
25-12-12 14:09:03.444 : --32--> 00000468_006.png | 35.22dB
25-12-12 14:09:05.045 : --33--> 00000468_037.png | 40.00dB
25-12-12 14:09:06.703 : --34--> 00000468_047.png | 38.24dB
25-12-12 14:09:08.317 : --35--> 00000481_000.png | 40.85dB
25-12-12 14:09:09.901 : --36--> 00000491_009.png | 41.41dB
25-12-12 14:09:11.728 : --37--> 00000491_011.png | 40.50dB
25-12-12 14:09:13.336 : --38--> 00000491_014.png | 37.99dB
25-12-12 14:09:15.198 : --39--> 00000494_007.png | 37.65dB
25-12-12 14:09:16.774 : --40--> 00000500_006.png | 39.58dB
25-12-12 14:09:18.590 : --41--> 00000506_022.png | 36.29dB
25-12-12 14:09:20.185 : --42--> 00000521_000.png | 40.78dB
25-12-12 14:09:21.969 : --43--> 00000526_001.png | 40.17dB
25-12-12 14:09:23.690 : --44--> 00000533_003.png | 38.23dB
25-12-12 14:09:25.279 : --45--> 00000547_007.png | 39.49dB
25-12-12 14:09:26.846 : --46--> 00000556_003.png | 39.84dB
25-12-12 14:09:28.629 : --47--> 00000573_004.png | 33.98dB
25-12-12 14:09:30.219 : --48--> 00000591_008.png | 41.58dB
25-12-12 14:09:31.931 : --49--> 00000613_004.png | 35.65dB
25-12-12 14:09:33.621 : --50--> 00000623_001.png | 40.10dB
25-12-12 14:09:35.230 : --51--> 00000638_000.png | 40.06dB
25-12-12 14:09:36.843 : --52--> 00000659_001.png | 43.34dB
25-12-12 14:09:38.452 : --53--> 00000704_000.png | 41.03dB
25-12-12 14:09:40.076 : --54--> 00000720_000.png | 40.39dB
25-12-12 14:09:42.006 : --55--> 00000731_008.png | 39.87dB
25-12-12 14:09:43.621 : --56--> 00000743_002.png | 34.83dB
25-12-12 14:09:45.223 : --57--> 00000756_004.png | 38.64dB
25-12-12 14:09:46.816 : --58--> 00000766_010.png | 34.51dB
25-12-12 14:09:48.717 : --59--> 00000776_000.png | 36.77dB
25-12-12 14:09:50.412 : --60--> 00000777_000.png | 39.03dB
25-12-12 14:09:52.040 : --61--> 00000791_000.png | 42.73dB
25-12-12 14:09:53.786 : --62--> 00000798_027.png | 33.14dB
25-12-12 14:09:55.409 : --63--> 00000809_004.png | 39.76dB
25-12-12 14:09:57.003 : --64--> 00000827_003.png | 33.28dB
25-12-12 14:09:58.575 : --65--> 00000827_009.png | 36.18dB
25-12-12 14:10:00.255 : --66--> 00000830_002.png | 35.34dB
25-12-12 14:10:02.092 : --67--> 00000830_005.png | 44.33dB
25-12-12 14:10:04.005 : --68--> 00000853_001.png | 41.40dB
25-12-12 14:10:05.607 : --69--> 00000938_006.png | 35.43dB
25-12-12 14:10:07.246 : --70--> 00000949_000.png | 44.83dB
25-12-12 14:10:08.845 : --71--> 00001029_012.png | 40.55dB
25-12-12 14:10:10.445 : --72--> 00001031_003.png | 39.30dB
25-12-12 14:10:12.648 : --73--> 00001043_005.png | 40.46dB
25-12-12 14:10:14.256 : --74--> 00001075_013.png | 33.48dB
25-12-12 14:10:16.478 : --75--> 00001075_042.png | 41.39dB
25-12-12 14:10:18.098 : --76--> 00001086_000.png | 42.42dB
25-12-12 14:10:20.374 : --77--> 00001088_000.png | 39.47dB
25-12-12 14:10:21.997 : --78--> 00001093_012.png | 38.00dB
25-12-12 14:10:24.208 : --79--> 00001094_002.png | 38.10dB
25-12-12 14:10:25.829 : --80--> 00001110_001.png | 42.66dB
25-12-12 14:10:27.762 : --81--> 00001148_001.png | 40.62dB
25-12-12 14:10:29.393 : --82--> 00001157_005.png | 37.31dB
25-12-12 14:10:31.194 : --83--> 00001170_009.png | 45.42dB
25-12-12 14:10:33.136 : --84--> 00001170_037.png | 38.55dB
25-12-12 14:10:35.349 : --85--> 00001182_011.png | 42.28dB
25-12-12 14:10:36.946 : --86--> 00001187_000.png | 38.84dB
25-12-12 14:10:39.178 : --87--> 00001192_000.png | 40.81dB
25-12-12 14:10:40.775 : --88--> 00001194_004.png | 39.88dB
25-12-12 14:10:42.964 : --89--> 00001210_000.png | 37.78dB
25-12-12 14:10:44.558 : --90--> 00001236_000.png | 39.69dB
25-12-12 14:10:46.768 : --91--> 00001247_004.png | 44.02dB
25-12-12 14:10:48.366 : --92--> 00001250_010.png | 42.55dB
25-12-12 14:10:50.591 : --93--> 00001268_004.png | 45.09dB
25-12-12 14:10:52.212 : --94--> 00001278_011.png | 32.80dB
25-12-12 14:10:54.423 : --95--> 00001285_003.png | 35.14dB
25-12-12 14:10:56.039 : --96--> 00001294_000.png | 38.93dB
25-12-12 14:10:58.286 : --97--> 00001301_024.png | 34.09dB
25-12-12 14:10:59.908 : --98--> 00001304_006.png | 40.30dB
25-12-12 14:11:02.107 : --99--> 00001324_000.png | 41.47dB
25-12-12 14:11:03.690 : -100--> 00001330_004.png | 37.93dB
25-12-12 14:11:04.093 : <epoch: 15, iter:  12,000, Average PSNR : 38.99dB

25-12-12 14:11:24.900 : <epoch: 15, iter:  12,050, lr:2.500e-05> G_loss: 6.788e-03 
25-12-12 14:11:45.643 : <epoch: 15, iter:  12,100, lr:2.500e-05> G_loss: 7.908e-03 
25-12-12 14:12:06.257 : <epoch: 15, iter:  12,150, lr:2.500e-05> G_loss: 3.468e-03 
25-12-12 14:12:26.855 : <epoch: 15, iter:  12,200, lr:2.500e-05> G_loss: 5.644e-03 
25-12-12 14:12:47.359 : <epoch: 15, iter:  12,250, lr:2.500e-05> G_loss: 7.198e-03 
25-12-12 14:13:07.872 : <epoch: 15, iter:  12,300, lr:2.500e-05> G_loss: 7.597e-03 
25-12-12 14:13:28.527 : <epoch: 15, iter:  12,350, lr:2.500e-05> G_loss: 5.229e-03 
25-12-12 14:13:49.261 : <epoch: 15, iter:  12,400, lr:2.500e-05> G_loss: 5.376e-03 
25-12-12 14:14:09.874 : <epoch: 15, iter:  12,450, lr:2.500e-05> G_loss: 4.075e-03 
25-12-12 14:14:30.373 : <epoch: 15, iter:  12,500, lr:2.500e-05> G_loss: 8.811e-03 
25-12-12 14:14:30.374 : Saving the model.
25-12-12 14:14:34.326 : ---1--> 00000033_000.png | 40.10dB
25-12-12 14:14:35.929 : ---2--> 00000042_006.png | 35.03dB
25-12-12 14:14:37.498 : ---3--> 00000054_004.png | 44.55dB
25-12-12 14:14:39.077 : ---4--> 00000061_007.png | 33.51dB
25-12-12 14:14:40.660 : ---5--> 00000103_005.png | 39.98dB
25-12-12 14:14:42.261 : ---6--> 00000116_021.png | 39.92dB
25-12-12 14:14:43.885 : ---7--> 00000165_006.png | 41.31dB
25-12-12 14:14:45.482 : ---8--> 00000179_006.png | 43.54dB
25-12-12 14:14:47.042 : ---9--> 00000181_050.png | 35.41dB
25-12-12 14:14:48.625 : --10--> 00000211_024.png | 38.08dB
25-12-12 14:14:50.190 : --11--> 00000211_037.png | 41.31dB
25-12-12 14:14:51.767 : --12--> 00000246_017.png | 41.77dB
25-12-12 14:14:53.368 : --13--> 00000248_009.png | 35.15dB
25-12-12 14:14:54.966 : --14--> 00000248_022.png | 39.65dB
25-12-12 14:14:56.546 : --15--> 00000248_026.png | 41.74dB
25-12-12 14:14:58.148 : --16--> 00000255_001.png | 33.85dB
25-12-12 14:14:59.758 : --17--> 00000279_000.png | 39.97dB
25-12-12 14:15:01.394 : --18--> 00000289_007.png | 39.64dB
25-12-12 14:15:02.992 : --19--> 00000331_000.png | 43.07dB
25-12-12 14:15:04.601 : --20--> 00000339_000.png | 39.07dB
25-12-12 14:15:06.194 : --21--> 00000360_005.png | 41.50dB
25-12-12 14:15:07.825 : --22--> 00000381_004.png | 40.25dB
25-12-12 14:15:09.428 : --23--> 00000398_005.png | 39.34dB
25-12-12 14:15:11.040 : --24--> 00000398_007.png | 33.23dB
25-12-12 14:15:12.653 : --25--> 00000402_006.png | 34.14dB
25-12-12 14:15:14.250 : --26--> 00000417_002.png | 40.40dB
25-12-12 14:15:15.853 : --27--> 00000437_000.png | 39.00dB
25-12-12 14:15:17.448 : --28--> 00000440_000.png | 39.73dB
25-12-12 14:15:19.066 : --29--> 00000443_004.png | 33.68dB
25-12-12 14:15:20.688 : --30--> 00000446_000.png | 40.53dB
25-12-12 14:15:22.301 : --31--> 00000459_045.png | 32.63dB
25-12-12 14:15:23.921 : --32--> 00000468_006.png | 35.23dB
25-12-12 14:15:25.537 : --33--> 00000468_037.png | 40.07dB
25-12-12 14:15:27.137 : --34--> 00000468_047.png | 38.35dB
25-12-12 14:15:28.752 : --35--> 00000481_000.png | 41.53dB
25-12-12 14:15:30.347 : --36--> 00000491_009.png | 41.43dB
25-12-12 14:15:31.914 : --37--> 00000491_011.png | 40.53dB
25-12-12 14:15:33.496 : --38--> 00000491_014.png | 38.05dB
25-12-12 14:15:35.095 : --39--> 00000494_007.png | 37.69dB
25-12-12 14:15:36.690 : --40--> 00000500_006.png | 39.68dB
25-12-12 14:15:38.298 : --41--> 00000506_022.png | 36.29dB
25-12-12 14:15:39.874 : --42--> 00000521_000.png | 40.97dB
25-12-12 14:15:41.449 : --43--> 00000526_001.png | 40.24dB
25-12-12 14:15:43.048 : --44--> 00000533_003.png | 38.28dB
25-12-12 14:15:44.679 : --45--> 00000547_007.png | 39.59dB
25-12-12 14:15:46.282 : --46--> 00000556_003.png | 39.96dB
25-12-12 14:15:47.874 : --47--> 00000573_004.png | 34.02dB
25-12-12 14:15:49.456 : --48--> 00000591_008.png | 41.72dB
25-12-12 14:15:51.097 : --49--> 00000613_004.png | 35.67dB
25-12-12 14:15:52.689 : --50--> 00000623_001.png | 40.16dB
25-12-12 14:15:54.310 : --51--> 00000638_000.png | 40.14dB
25-12-12 14:15:55.893 : --52--> 00000659_001.png | 43.70dB
25-12-12 14:15:57.518 : --53--> 00000704_000.png | 41.24dB
25-12-12 14:15:59.142 : --54--> 00000720_000.png | 40.55dB
25-12-12 14:16:00.762 : --55--> 00000731_008.png | 39.96dB
25-12-12 14:16:02.358 : --56--> 00000743_002.png | 34.95dB
25-12-12 14:16:03.995 : --57--> 00000756_004.png | 39.09dB
25-12-12 14:16:05.599 : --58--> 00000766_010.png | 34.54dB
25-12-12 14:16:07.210 : --59--> 00000776_000.png | 37.02dB
25-12-12 14:16:08.932 : --60--> 00000777_000.png | 39.60dB
25-12-12 14:16:10.542 : --61--> 00000791_000.png | 43.13dB
25-12-12 14:16:12.139 : --62--> 00000798_027.png | 33.17dB
25-12-12 14:16:13.747 : --63--> 00000809_004.png | 39.86dB
25-12-12 14:16:15.379 : --64--> 00000827_003.png | 33.33dB
25-12-12 14:16:16.938 : --65--> 00000827_009.png | 36.17dB
25-12-12 14:16:18.538 : --66--> 00000830_002.png | 35.39dB
25-12-12 14:16:20.120 : --67--> 00000830_005.png | 44.41dB
25-12-12 14:16:21.719 : --68--> 00000853_001.png | 41.71dB
25-12-12 14:16:23.319 : --69--> 00000938_006.png | 35.41dB
25-12-12 14:16:24.932 : --70--> 00000949_000.png | 45.27dB
25-12-12 14:16:26.536 : --71--> 00001029_012.png | 40.64dB
25-12-12 14:16:28.130 : --72--> 00001031_003.png | 39.42dB
25-12-12 14:16:29.740 : --73--> 00001043_005.png | 40.55dB
25-12-12 14:16:31.332 : --74--> 00001075_013.png | 33.49dB
25-12-12 14:16:32.928 : --75--> 00001075_042.png | 41.52dB
25-12-12 14:16:34.519 : --76--> 00001086_000.png | 42.46dB
25-12-12 14:16:36.093 : --77--> 00001088_000.png | 39.58dB
25-12-12 14:16:37.685 : --78--> 00001093_012.png | 38.03dB
25-12-12 14:16:39.292 : --79--> 00001094_002.png | 38.24dB
25-12-12 14:16:40.911 : --80--> 00001110_001.png | 42.93dB
25-12-12 14:16:42.485 : --81--> 00001148_001.png | 40.81dB
25-12-12 14:16:44.070 : --82--> 00001157_005.png | 37.65dB
25-12-12 14:16:45.677 : --83--> 00001170_009.png | 45.93dB
25-12-12 14:16:47.266 : --84--> 00001170_037.png | 38.70dB
25-12-12 14:16:48.841 : --85--> 00001182_011.png | 42.67dB
25-12-12 14:16:50.432 : --86--> 00001187_000.png | 38.79dB
25-12-12 14:16:51.998 : --87--> 00001192_000.png | 40.95dB
25-12-12 14:16:53.590 : --88--> 00001194_004.png | 39.93dB
25-12-12 14:16:55.184 : --89--> 00001210_000.png | 38.24dB
25-12-12 14:16:56.800 : --90--> 00001236_000.png | 39.78dB
25-12-12 14:16:58.392 : --91--> 00001247_004.png | 44.47dB
25-12-12 14:16:59.978 : --92--> 00001250_010.png | 42.70dB
25-12-12 14:17:01.558 : --93--> 00001268_004.png | 45.60dB
25-12-12 14:17:03.176 : --94--> 00001278_011.png | 32.82dB
25-12-12 14:17:04.749 : --95--> 00001285_003.png | 35.17dB
25-12-12 14:17:06.316 : --96--> 00001294_000.png | 38.96dB
25-12-12 14:17:07.891 : --97--> 00001301_024.png | 34.11dB
25-12-12 14:17:09.508 : --98--> 00001304_006.png | 40.38dB
25-12-12 14:17:11.138 : --99--> 00001324_000.png | 41.72dB
25-12-12 14:17:12.712 : -100--> 00001330_004.png | 37.99dB
25-12-12 14:17:13.076 : <epoch: 15, iter:  12,500, Average PSNR : 39.13dB

25-12-12 14:17:33.688 : <epoch: 15, iter:  12,550, lr:2.500e-05> G_loss: 5.909e-03 
25-12-12 14:17:54.475 : <epoch: 15, iter:  12,600, lr:2.500e-05> G_loss: 4.035e-03 
25-12-12 14:18:15.123 : <epoch: 15, iter:  12,650, lr:2.500e-05> G_loss: 7.470e-03 
25-12-12 14:18:35.596 : <epoch: 15, iter:  12,700, lr:2.500e-05> G_loss: 6.136e-03 
25-12-12 14:18:56.378 : <epoch: 15, iter:  12,750, lr:2.500e-05> G_loss: 4.538e-03 
25-12-12 14:19:21.964 : <epoch: 16, iter:  12,800, lr:2.500e-05> G_loss: 5.827e-03 
25-12-12 14:19:42.738 : <epoch: 16, iter:  12,850, lr:2.500e-05> G_loss: 7.425e-03 
25-12-12 14:20:03.209 : <epoch: 16, iter:  12,900, lr:2.500e-05> G_loss: 6.182e-03 
25-12-12 14:20:23.824 : <epoch: 16, iter:  12,950, lr:2.500e-05> G_loss: 4.214e-03 
25-12-12 14:20:44.477 : <epoch: 16, iter:  13,000, lr:2.500e-05> G_loss: 6.605e-03 
25-12-12 14:20:44.478 : Saving the model.
25-12-12 14:20:48.424 : ---1--> 00000033_000.png | 40.07dB
25-12-12 14:20:50.032 : ---2--> 00000042_006.png | 35.04dB
25-12-12 14:20:51.621 : ---3--> 00000054_004.png | 44.28dB
25-12-12 14:20:53.203 : ---4--> 00000061_007.png | 33.48dB
25-12-12 14:20:54.806 : ---5--> 00000103_005.png | 39.89dB
25-12-12 14:20:56.393 : ---6--> 00000116_021.png | 39.88dB
25-12-12 14:20:57.996 : ---7--> 00000165_006.png | 41.23dB
25-12-12 14:20:59.589 : ---8--> 00000179_006.png | 43.34dB
25-12-12 14:21:01.188 : ---9--> 00000181_050.png | 35.40dB
25-12-12 14:21:02.769 : --10--> 00000211_024.png | 38.05dB
25-12-12 14:21:04.346 : --11--> 00000211_037.png | 41.13dB
25-12-12 14:21:05.910 : --12--> 00000246_017.png | 41.63dB
25-12-12 14:21:07.506 : --13--> 00000248_009.png | 35.12dB
25-12-12 14:21:09.091 : --14--> 00000248_022.png | 39.57dB
25-12-12 14:21:10.693 : --15--> 00000248_026.png | 41.58dB
25-12-12 14:21:12.272 : --16--> 00000255_001.png | 33.82dB
25-12-12 14:21:13.873 : --17--> 00000279_000.png | 39.87dB
25-12-12 14:21:15.514 : --18--> 00000289_007.png | 39.57dB
25-12-12 14:21:17.106 : --19--> 00000331_000.png | 42.83dB
25-12-12 14:21:18.780 : --20--> 00000339_000.png | 39.01dB
25-12-12 14:21:20.351 : --21--> 00000360_005.png | 41.38dB
25-12-12 14:21:21.947 : --22--> 00000381_004.png | 40.16dB
25-12-12 14:21:23.529 : --23--> 00000398_005.png | 39.27dB
25-12-12 14:21:25.101 : --24--> 00000398_007.png | 33.23dB
25-12-12 14:21:26.729 : --25--> 00000402_006.png | 34.11dB
25-12-12 14:21:28.328 : --26--> 00000417_002.png | 40.32dB
25-12-12 14:21:29.930 : --27--> 00000437_000.png | 38.97dB
25-12-12 14:21:31.511 : --28--> 00000440_000.png | 39.70dB
25-12-12 14:21:33.104 : --29--> 00000443_004.png | 33.66dB
25-12-12 14:21:34.693 : --30--> 00000446_000.png | 40.43dB
25-12-12 14:21:36.273 : --31--> 00000459_045.png | 32.57dB
25-12-12 14:21:37.853 : --32--> 00000468_006.png | 35.19dB
25-12-12 14:21:39.411 : --33--> 00000468_037.png | 40.01dB
25-12-12 14:21:41.011 : --34--> 00000468_047.png | 38.35dB
25-12-12 14:21:42.614 : --35--> 00000481_000.png | 40.62dB
25-12-12 14:21:44.169 : --36--> 00000491_009.png | 41.35dB
25-12-12 14:21:45.749 : --37--> 00000491_011.png | 40.49dB
25-12-12 14:21:47.335 : --38--> 00000491_014.png | 37.67dB
25-12-12 14:21:48.905 : --39--> 00000494_007.png | 37.66dB
25-12-12 14:21:50.486 : --40--> 00000500_006.png | 39.58dB
25-12-12 14:21:52.032 : --41--> 00000506_022.png | 36.29dB
25-12-12 14:21:53.604 : --42--> 00000521_000.png | 40.87dB
25-12-12 14:21:55.157 : --43--> 00000526_001.png | 40.18dB
25-12-12 14:21:56.723 : --44--> 00000533_003.png | 38.25dB
25-12-12 14:21:58.279 : --45--> 00000547_007.png | 39.51dB
25-12-12 14:21:59.859 : --46--> 00000556_003.png | 39.94dB
25-12-12 14:22:01.446 : --47--> 00000573_004.png | 33.99dB
25-12-12 14:22:03.032 : --48--> 00000591_008.png | 41.61dB
25-12-12 14:22:04.642 : --49--> 00000613_004.png | 35.40dB
25-12-12 14:22:06.218 : --50--> 00000623_001.png | 40.10dB
25-12-12 14:22:07.791 : --51--> 00000638_000.png | 40.07dB
25-12-12 14:22:09.397 : --52--> 00000659_001.png | 43.44dB
25-12-12 14:22:11.005 : --53--> 00000704_000.png | 41.10dB
25-12-12 14:22:12.612 : --54--> 00000720_000.png | 40.64dB
25-12-12 14:22:14.209 : --55--> 00000731_008.png | 39.89dB
25-12-12 14:22:15.807 : --56--> 00000743_002.png | 34.78dB
25-12-12 14:22:17.409 : --57--> 00000756_004.png | 38.54dB
25-12-12 14:22:19.006 : --58--> 00000766_010.png | 34.51dB
25-12-12 14:22:20.607 : --59--> 00000776_000.png | 36.92dB
25-12-12 14:22:22.202 : --60--> 00000777_000.png | 39.52dB
25-12-12 14:22:23.800 : --61--> 00000791_000.png | 42.94dB
25-12-12 14:22:25.396 : --62--> 00000798_027.png | 33.13dB
25-12-12 14:22:27.000 : --63--> 00000809_004.png | 39.76dB
25-12-12 14:22:28.596 : --64--> 00000827_003.png | 33.29dB
25-12-12 14:22:30.174 : --65--> 00000827_009.png | 36.16dB
25-12-12 14:22:31.770 : --66--> 00000830_002.png | 35.35dB
25-12-12 14:22:33.323 : --67--> 00000830_005.png | 44.19dB
25-12-12 14:22:34.901 : --68--> 00000853_001.png | 41.55dB
25-12-12 14:22:36.472 : --69--> 00000938_006.png | 35.27dB
25-12-12 14:22:38.051 : --70--> 00000949_000.png | 44.92dB
25-12-12 14:22:39.619 : --71--> 00001029_012.png | 40.53dB
25-12-12 14:22:41.215 : --72--> 00001031_003.png | 39.32dB
25-12-12 14:22:42.799 : --73--> 00001043_005.png | 40.42dB
25-12-12 14:22:44.382 : --74--> 00001075_013.png | 33.46dB
25-12-12 14:22:45.960 : --75--> 00001075_042.png | 41.07dB
25-12-12 14:22:47.507 : --76--> 00001086_000.png | 42.35dB
25-12-12 14:22:49.067 : --77--> 00001088_000.png | 39.51dB
25-12-12 14:22:50.650 : --78--> 00001093_012.png | 37.99dB
25-12-12 14:22:52.220 : --79--> 00001094_002.png | 38.13dB
25-12-12 14:22:53.776 : --80--> 00001110_001.png | 42.74dB
25-12-12 14:22:55.344 : --81--> 00001148_001.png | 40.72dB
25-12-12 14:22:56.938 : --82--> 00001157_005.png | 37.06dB
25-12-12 14:22:58.518 : --83--> 00001170_009.png | 45.55dB
25-12-12 14:23:00.112 : --84--> 00001170_037.png | 38.66dB
25-12-12 14:23:01.701 : --85--> 00001182_011.png | 42.48dB
25-12-12 14:23:03.285 : --86--> 00001187_000.png | 38.57dB
25-12-12 14:23:04.887 : --87--> 00001192_000.png | 40.83dB
25-12-12 14:23:06.484 : --88--> 00001194_004.png | 39.89dB
25-12-12 14:23:08.066 : --89--> 00001210_000.png | 37.99dB
25-12-12 14:23:09.652 : --90--> 00001236_000.png | 39.69dB
25-12-12 14:23:11.237 : --91--> 00001247_004.png | 44.17dB
25-12-12 14:23:12.818 : --92--> 00001250_010.png | 42.50dB
25-12-12 14:23:14.372 : --93--> 00001268_004.png | 45.26dB
25-12-12 14:23:15.959 : --94--> 00001278_011.png | 32.79dB
25-12-12 14:23:17.532 : --95--> 00001285_003.png | 35.15dB
25-12-12 14:23:19.136 : --96--> 00001294_000.png | 38.93dB
25-12-12 14:23:20.729 : --97--> 00001301_024.png | 34.07dB
25-12-12 14:23:22.296 : --98--> 00001304_006.png | 40.28dB
25-12-12 14:23:23.879 : --99--> 00001324_000.png | 41.57dB
25-12-12 14:23:25.459 : -100--> 00001330_004.png | 37.92dB
25-12-12 14:23:25.831 : <epoch: 16, iter:  13,000, Average PSNR : 39.01dB

25-12-12 14:23:46.677 : <epoch: 16, iter:  13,050, lr:2.500e-05> G_loss: 5.038e-03 
25-12-12 14:24:07.269 : <epoch: 16, iter:  13,100, lr:2.500e-05> G_loss: 5.373e-03 
25-12-12 14:24:27.710 : <epoch: 16, iter:  13,150, lr:2.500e-05> G_loss: 4.869e-03 
25-12-12 14:24:48.279 : <epoch: 16, iter:  13,200, lr:2.500e-05> G_loss: 7.891e-03 
25-12-12 14:25:08.978 : <epoch: 16, iter:  13,250, lr:2.500e-05> G_loss: 5.015e-03 
25-12-12 14:25:29.695 : <epoch: 16, iter:  13,300, lr:2.500e-05> G_loss: 5.534e-03 
25-12-12 14:25:50.272 : <epoch: 16, iter:  13,350, lr:2.500e-05> G_loss: 5.742e-03 
25-12-12 14:26:10.775 : <epoch: 16, iter:  13,400, lr:2.500e-05> G_loss: 5.934e-03 
25-12-12 14:26:31.369 : <epoch: 16, iter:  13,450, lr:2.500e-05> G_loss: 5.201e-03 
25-12-12 14:26:52.197 : <epoch: 16, iter:  13,500, lr:2.500e-05> G_loss: 4.548e-03 
25-12-12 14:26:52.197 : Saving the model.
25-12-12 14:26:56.147 : ---1--> 00000033_000.png | 40.13dB
25-12-12 14:26:57.742 : ---2--> 00000042_006.png | 35.06dB
25-12-12 14:26:59.321 : ---3--> 00000054_004.png | 44.51dB
25-12-12 14:27:00.894 : ---4--> 00000061_007.png | 33.52dB
25-12-12 14:27:02.457 : ---5--> 00000103_005.png | 39.98dB
25-12-12 14:27:04.053 : ---6--> 00000116_021.png | 39.91dB
25-12-12 14:27:05.638 : ---7--> 00000165_006.png | 41.60dB
25-12-12 14:27:07.196 : ---8--> 00000179_006.png | 43.53dB
25-12-12 14:27:08.756 : ---9--> 00000181_050.png | 35.44dB
25-12-12 14:27:10.327 : --10--> 00000211_024.png | 38.11dB
25-12-12 14:27:11.918 : --11--> 00000211_037.png | 41.34dB
25-12-12 14:27:13.533 : --12--> 00000246_017.png | 41.80dB
25-12-12 14:27:15.125 : --13--> 00000248_009.png | 35.16dB
25-12-12 14:27:16.707 : --14--> 00000248_022.png | 39.64dB
25-12-12 14:27:18.310 : --15--> 00000248_026.png | 41.70dB
25-12-12 14:27:19.893 : --16--> 00000255_001.png | 33.91dB
25-12-12 14:27:21.467 : --17--> 00000279_000.png | 39.95dB
25-12-12 14:27:23.072 : --18--> 00000289_007.png | 39.64dB
25-12-12 14:27:24.669 : --19--> 00000331_000.png | 43.10dB
25-12-12 14:27:26.235 : --20--> 00000339_000.png | 39.07dB
25-12-12 14:27:27.844 : --21--> 00000360_005.png | 41.52dB
25-12-12 14:27:29.428 : --22--> 00000381_004.png | 40.24dB
25-12-12 14:27:31.039 : --23--> 00000398_005.png | 39.35dB
25-12-12 14:27:32.613 : --24--> 00000398_007.png | 33.40dB
25-12-12 14:27:34.195 : --25--> 00000402_006.png | 34.17dB
25-12-12 14:27:35.769 : --26--> 00000417_002.png | 40.40dB
25-12-12 14:27:37.365 : --27--> 00000437_000.png | 39.06dB
25-12-12 14:27:38.921 : --28--> 00000440_000.png | 39.75dB
25-12-12 14:27:40.481 : --29--> 00000443_004.png | 33.70dB
25-12-12 14:27:42.048 : --30--> 00000446_000.png | 40.54dB
25-12-12 14:27:43.618 : --31--> 00000459_045.png | 32.67dB
25-12-12 14:27:45.179 : --32--> 00000468_006.png | 35.28dB
25-12-12 14:27:46.752 : --33--> 00000468_037.png | 40.09dB
25-12-12 14:27:48.313 : --34--> 00000468_047.png | 38.39dB
25-12-12 14:27:49.894 : --35--> 00000481_000.png | 40.81dB
25-12-12 14:27:51.450 : --36--> 00000491_009.png | 41.43dB
25-12-12 14:27:53.012 : --37--> 00000491_011.png | 40.55dB
25-12-12 14:27:54.573 : --38--> 00000491_014.png | 37.98dB
25-12-12 14:27:56.153 : --39--> 00000494_007.png | 37.73dB
25-12-12 14:27:57.747 : --40--> 00000500_006.png | 39.68dB
25-12-12 14:27:59.307 : --41--> 00000506_022.png | 36.32dB
25-12-12 14:28:00.886 : --42--> 00000521_000.png | 41.02dB
25-12-12 14:28:02.463 : --43--> 00000526_001.png | 40.24dB
25-12-12 14:28:04.028 : --44--> 00000533_003.png | 38.33dB
25-12-12 14:28:05.621 : --45--> 00000547_007.png | 39.58dB
25-12-12 14:28:07.183 : --46--> 00000556_003.png | 39.95dB
25-12-12 14:28:08.763 : --47--> 00000573_004.png | 34.07dB
25-12-12 14:28:10.356 : --48--> 00000591_008.png | 41.71dB
25-12-12 14:28:11.945 : --49--> 00000613_004.png | 35.83dB
25-12-12 14:28:13.548 : --50--> 00000623_001.png | 40.18dB
25-12-12 14:28:15.162 : --51--> 00000638_000.png | 40.13dB
25-12-12 14:28:16.742 : --52--> 00000659_001.png | 43.71dB
25-12-12 14:28:18.323 : --53--> 00000704_000.png | 41.23dB
25-12-12 14:28:19.930 : --54--> 00000720_000.png | 40.58dB
25-12-12 14:28:21.530 : --55--> 00000731_008.png | 39.97dB
25-12-12 14:28:23.110 : --56--> 00000743_002.png | 35.04dB
25-12-12 14:28:24.707 : --57--> 00000756_004.png | 38.89dB
25-12-12 14:28:26.308 : --58--> 00000766_010.png | 34.56dB
25-12-12 14:28:27.896 : --59--> 00000776_000.png | 36.98dB
25-12-12 14:28:29.496 : --60--> 00000777_000.png | 39.58dB
25-12-12 14:28:31.135 : --61--> 00000791_000.png | 43.15dB
25-12-12 14:28:32.733 : --62--> 00000798_027.png | 33.17dB
25-12-12 14:28:34.315 : --63--> 00000809_004.png | 39.89dB
25-12-12 14:28:35.909 : --64--> 00000827_003.png | 33.35dB
25-12-12 14:28:37.510 : --65--> 00000827_009.png | 36.20dB
25-12-12 14:28:39.104 : --66--> 00000830_002.png | 35.42dB
25-12-12 14:28:40.695 : --67--> 00000830_005.png | 44.38dB
25-12-12 14:28:42.273 : --68--> 00000853_001.png | 41.74dB
25-12-12 14:28:43.885 : --69--> 00000938_006.png | 35.54dB
25-12-12 14:28:45.479 : --70--> 00000949_000.png | 45.26dB
25-12-12 14:28:47.044 : --71--> 00001029_012.png | 40.65dB
25-12-12 14:28:48.617 : --72--> 00001031_003.png | 39.44dB
25-12-12 14:28:50.178 : --73--> 00001043_005.png | 40.57dB
25-12-12 14:28:51.738 : --74--> 00001075_013.png | 33.49dB
25-12-12 14:28:53.308 : --75--> 00001075_042.png | 41.49dB
25-12-12 14:28:54.865 : --76--> 00001086_000.png | 42.50dB
25-12-12 14:28:56.420 : --77--> 00001088_000.png | 39.60dB
25-12-12 14:28:57.991 : --78--> 00001093_012.png | 38.06dB
25-12-12 14:28:59.565 : --79--> 00001094_002.png | 38.30dB
25-12-12 14:29:01.175 : --80--> 00001110_001.png | 42.93dB
25-12-12 14:29:02.760 : --81--> 00001148_001.png | 40.83dB
25-12-12 14:29:05.914 : --83--> 00001170_009.png | 45.94dB
25-12-12 14:29:07.495 : --84--> 00001170_037.png | 38.79dB
25-12-12 14:29:09.076 : --85--> 00001182_011.png | 42.68dB
25-12-12 14:29:10.662 : --86--> 00001187_000.png | 38.86dB
25-12-12 14:29:12.252 : --87--> 00001192_000.png | 40.95dB
25-12-12 14:29:13.851 : --88--> 00001194_004.png | 39.95dB
25-12-12 14:29:15.448 : --89--> 00001210_000.png | 38.28dB
25-12-12 14:29:17.030 : --90--> 00001236_000.png | 39.79dB
25-12-12 14:29:18.607 : --91--> 00001247_004.png | 44.50dB
25-12-12 14:29:20.202 : --92--> 00001250_010.png | 42.73dB
25-12-12 14:29:21.762 : --93--> 00001268_004.png | 45.61dB
25-12-12 14:29:23.332 : --94--> 00001278_011.png | 32.83dB
25-12-12 14:29:24.910 : --95--> 00001285_003.png | 35.20dB
25-12-12 14:29:26.500 : --96--> 00001294_000.png | 39.00dB
25-12-12 14:29:28.071 : --97--> 00001301_024.png | 34.13dB
25-12-12 14:29:29.688 : --98--> 00001304_006.png | 40.38dB
25-12-12 14:29:31.263 : --99--> 00001324_000.png | 41.73dB
25-12-12 14:29:32.845 : -100--> 00001330_004.png | 38.01dB
25-12-12 14:29:33.239 : <epoch: 16, iter:  13,500, Average PSNR : 39.14dB

25-12-12 14:29:58.852 : <epoch: 17, iter:  13,550, lr:2.500e-05> G_loss: 5.403e-03 
25-12-12 14:30:19.572 : <epoch: 17, iter:  13,600, lr:2.500e-05> G_loss: 5.583e-03 
25-12-12 14:30:40.271 : <epoch: 17, iter:  13,650, lr:2.500e-05> G_loss: 4.337e-03 
25-12-12 14:31:00.782 : <epoch: 17, iter:  13,700, lr:2.500e-05> G_loss: 3.919e-03 
25-12-12 14:31:21.446 : <epoch: 17, iter:  13,750, lr:2.500e-05> G_loss: 5.497e-03 
25-12-12 14:31:42.132 : <epoch: 17, iter:  13,800, lr:2.500e-05> G_loss: 4.103e-03 
25-12-12 14:32:02.604 : <epoch: 17, iter:  13,850, lr:2.500e-05> G_loss: 6.057e-03 
25-12-12 14:32:23.219 : <epoch: 17, iter:  13,900, lr:2.500e-05> G_loss: 6.245e-03 
25-12-12 14:32:43.928 : <epoch: 17, iter:  13,950, lr:2.500e-05> G_loss: 3.300e-03 
25-12-12 14:33:04.618 : <epoch: 17, iter:  14,000, lr:2.500e-05> G_loss: 4.960e-03 
25-12-12 14:33:04.618 : Saving the model.
25-12-12 14:33:08.623 : ---1--> 00000033_000.png | 40.16dB
25-12-12 14:33:10.332 : ---2--> 00000042_006.png | 35.07dB
25-12-12 14:33:12.159 : ---3--> 00000054_004.png | 44.62dB
25-12-12 14:33:13.742 : ---4--> 00000061_007.png | 33.52dB
25-12-12 14:33:15.445 : ---5--> 00000103_005.png | 40.02dB
25-12-12 14:33:17.222 : ---6--> 00000116_021.png | 39.97dB
25-12-12 14:33:19.104 : ---7--> 00000165_006.png | 41.49dB
25-12-12 14:33:20.746 : ---8--> 00000179_006.png | 43.61dB
25-12-12 14:33:22.482 : ---9--> 00000181_050.png | 35.42dB
25-12-12 14:33:24.173 : --10--> 00000211_024.png | 38.14dB
25-12-12 14:33:25.855 : --11--> 00000211_037.png | 41.35dB
25-12-12 14:33:27.664 : --12--> 00000246_017.png | 41.91dB
25-12-12 14:33:29.480 : --13--> 00000248_009.png | 35.17dB
25-12-12 14:33:31.469 : --14--> 00000248_022.png | 39.70dB
25-12-12 14:33:33.691 : --15--> 00000248_026.png | 41.81dB
25-12-12 14:33:35.402 : --16--> 00000255_001.png | 33.90dB
25-12-12 14:33:37.224 : --17--> 00000279_000.png | 39.99dB
25-12-12 14:33:39.137 : --18--> 00000289_007.png | 39.69dB
25-12-12 14:33:41.053 : --19--> 00000331_000.png | 43.12dB
25-12-12 14:33:42.965 : --20--> 00000339_000.png | 39.13dB
25-12-12 14:33:44.599 : --21--> 00000360_005.png | 41.57dB
25-12-12 14:33:46.245 : --22--> 00000381_004.png | 40.29dB
25-12-12 14:33:47.863 : --23--> 00000398_005.png | 39.38dB
25-12-12 14:33:49.515 : --24--> 00000398_007.png | 33.36dB
25-12-12 14:33:51.269 : --25--> 00000402_006.png | 34.17dB
25-12-12 14:33:53.500 : --26--> 00000417_002.png | 40.46dB
25-12-12 14:33:55.272 : --27--> 00000437_000.png | 39.07dB
25-12-12 14:33:57.063 : --28--> 00000440_000.png | 39.79dB
25-12-12 14:33:58.771 : --29--> 00000443_004.png | 33.70dB
25-12-12 14:34:00.578 : --30--> 00000446_000.png | 40.56dB
25-12-12 14:34:02.373 : --31--> 00000459_045.png | 32.71dB
25-12-12 14:34:04.165 : --32--> 00000468_006.png | 35.28dB
25-12-12 14:34:05.871 : --33--> 00000468_037.png | 40.11dB
25-12-12 14:34:07.727 : --34--> 00000468_047.png | 38.42dB
25-12-12 14:34:09.504 : --35--> 00000481_000.png | 41.52dB
25-12-12 14:34:11.375 : --36--> 00000491_009.png | 41.46dB
25-12-12 14:34:13.044 : --37--> 00000491_011.png | 40.60dB
25-12-12 14:34:14.778 : --38--> 00000491_014.png | 37.98dB
25-12-12 14:34:16.556 : --39--> 00000494_007.png | 37.75dB
25-12-12 14:34:18.200 : --40--> 00000500_006.png | 39.72dB
25-12-12 14:34:19.911 : --41--> 00000506_022.png | 36.35dB
25-12-12 14:34:21.862 : --42--> 00000521_000.png | 41.04dB
25-12-12 14:34:23.534 : --43--> 00000526_001.png | 40.29dB
25-12-12 14:34:25.787 : --44--> 00000533_003.png | 38.36dB
25-12-12 14:34:27.418 : --45--> 00000547_007.png | 39.64dB
25-12-12 14:34:29.194 : --46--> 00000556_003.png | 40.05dB
25-12-12 14:34:30.832 : --47--> 00000573_004.png | 34.05dB
25-12-12 14:34:32.522 : --48--> 00000591_008.png | 41.75dB
25-12-12 14:34:34.300 : --49--> 00000613_004.png | 35.95dB
25-12-12 14:34:36.031 : --50--> 00000623_001.png | 40.21dB
25-12-12 14:34:37.704 : --51--> 00000638_000.png | 40.20dB
25-12-12 14:34:39.316 : --52--> 00000659_001.png | 43.74dB
25-12-12 14:34:41.244 : --53--> 00000704_000.png | 41.27dB
25-12-12 14:34:43.008 : --54--> 00000720_000.png | 40.58dB
25-12-12 14:34:44.689 : --55--> 00000731_008.png | 40.00dB
25-12-12 14:34:46.418 : --56--> 00000743_002.png | 35.14dB
25-12-12 14:34:48.366 : --57--> 00000756_004.png | 38.89dB
25-12-12 14:34:50.187 : --58--> 00000766_010.png | 34.56dB
25-12-12 14:34:52.028 : --59--> 00000776_000.png | 37.28dB
25-12-12 14:34:53.643 : --60--> 00000777_000.png | 39.58dB
25-12-12 14:34:55.436 : --61--> 00000791_000.png | 43.20dB
25-12-12 14:34:57.058 : --62--> 00000798_027.png | 33.18dB
25-12-12 14:34:58.702 : --63--> 00000809_004.png | 39.94dB
25-12-12 14:35:00.545 : --64--> 00000827_003.png | 33.35dB
25-12-12 14:35:02.808 : --65--> 00000827_009.png | 36.23dB
25-12-12 14:35:04.617 : --66--> 00000830_002.png | 35.41dB
25-12-12 14:35:06.914 : --67--> 00000830_005.png | 44.43dB
25-12-12 14:35:08.514 : --68--> 00000853_001.png | 41.85dB
25-12-12 14:35:10.356 : --69--> 00000938_006.png | 35.64dB
25-12-12 14:35:12.295 : --70--> 00000949_000.png | 45.34dB
25-12-12 14:35:14.001 : --71--> 00001029_012.png | 40.69dB
25-12-12 14:35:15.672 : --72--> 00001031_003.png | 39.44dB
25-12-12 14:35:17.595 : --73--> 00001043_005.png | 40.56dB
25-12-12 14:35:19.325 : --74--> 00001075_013.png | 33.49dB
25-12-12 14:35:21.060 : --75--> 00001075_042.png | 41.55dB
25-12-12 14:35:22.973 : --76--> 00001086_000.png | 42.53dB
25-12-12 14:35:24.698 : --77--> 00001088_000.png | 39.62dB
25-12-12 14:35:26.623 : --78--> 00001093_012.png | 38.10dB
25-12-12 14:35:28.209 : --79--> 00001094_002.png | 38.33dB
25-12-12 14:35:30.094 : --80--> 00001110_001.png | 42.97dB
25-12-12 14:35:32.019 : --81--> 00001148_001.png | 40.91dB
25-12-12 14:35:33.776 : --82--> 00001157_005.png | 37.54dB
25-12-12 14:35:35.539 : --83--> 00001170_009.png | 46.00dB
25-12-12 14:35:37.202 : --84--> 00001170_037.png | 38.85dB
25-12-12 14:35:38.894 : --85--> 00001182_011.png | 42.74dB
25-12-12 14:35:40.784 : --86--> 00001187_000.png | 38.95dB
25-12-12 14:35:42.359 : --87--> 00001192_000.png | 40.99dB
25-12-12 14:35:44.244 : --88--> 00001194_004.png | 40.00dB
25-12-12 14:35:45.890 : --89--> 00001210_000.png | 38.41dB
25-12-12 14:35:47.560 : --90--> 00001236_000.png | 39.85dB
25-12-12 14:35:49.223 : --91--> 00001247_004.png | 44.55dB