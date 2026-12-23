import torch.nn as nn

IMAGE_SIZE = 64
CLASSES = ['paper','rock','scissors']

class SimpleCNN(nn.Module):
    
    def __init__(self): # 생성자(초기화함수)
        super().__init__() # 부모 클래스의 생성자 호출
        self.features = nn.Sequential( # 여러 계층의 특징을 추출한것
            nn.Conv2d(3, 16, 3, padding = 1), # 3 : 3채널(BGR), 16개 특징 뽑기(Output), 3사이즈
            nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding = 1),
            nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, 3, padding = 1),
            nn.ReLU(), nn.MaxPool2d(2)
        )
        
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64 * 8 * 8, 128),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(128, 3)
        )
        
    def forward(self, x):
        x = self.features(x)
        return self.classifier(x)