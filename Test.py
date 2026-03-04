# 1. 导入必要的库
import tensorflow as tf
from tensorflow.keras import layers, models
import matplotlib.pyplot as plt

# 2. 加载并预处理MNIST手写数字数据集（内置数据集，无需手动下载）
# MNIST包含6万张训练图片、1万张测试图片，每张是28x28的灰度手写数字（0-9）
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()

# 预处理1：将像素值从0-255归一化到0-1（深度学习中归一化能提升模型训练效率）
x_train = x_train / 255.0
x_test = x_test / 255.0

# 预处理2：将数据形状调整为模型需要的格式（样本数, 28, 28, 1），1表示单通道（灰度图）
x_train = x_train.reshape(-1, 28, 28, 1)
x_test = x_test.reshape(-1, 28, 28, 1)

# 3. 构建简单的深度学习模型（卷积神经网络CNN，入门级结构）
# CNN是处理图像的经典网络，比纯全连接网络效果更好
model = models.Sequential([
    # 卷积层1：提取图像基础特征（边缘、线条）
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(28, 28, 1)),
    # 池化层1：降维，减少计算量，保留关键特征
    layers.MaxPooling2D((2, 2)),
    # 卷积层2：提取更复杂的特征（数字轮廓）
    layers.Conv2D(64, (3, 3), activation='relu'),
    # 池化层2
    layers.MaxPooling2D((2, 2)),
    # 卷积层3
    layers.Conv2D(64, (3, 3), activation='relu'),
    # 展平层：将多维特征转换为一维，连接全连接层
    layers.Flatten(),
    # 全连接层1：特征整合
    layers.Dense(64, activation='relu'),
    # 输出层：10个神经元对应0-9数字，softmax激活输出概率（总和为1）
    layers.Dense(10, activation='softmax')
])

# 4. 编译模型（配置训练参数）
model.compile(
    optimizer='adam',  # 优化器：Adam是入门首选，自适应学习率
    loss='sparse_categorical_crossentropy',  # 损失函数：适合整数标签的分类问题
    metrics=['accuracy']  # 评估指标：准确率
)

# 5. 训练模型
# epochs：训练轮数（遍历全部训练数据的次数），batch_size：每次训练的样本数
history = model.fit(
    x_train, y_train,
    epochs=5,  # 入门选5轮，足够看到明显效果，轮数越多精度越高但耗时更长
    batch_size=64,
    validation_split=0.1  # 用10%的训练数据做验证，监控过拟合
)

# 6. 评估模型（用测试集检验泛化能力）
test_loss, test_acc = model.evaluate(x_test, y_test, verbose=2)
print(f"\n测试集准确率：{test_acc:.4f}")  # 正常情况下准确率能达到98%以上

# 7. 可视化训练过程（准确率变化）
plt.plot(history.history['accuracy'], label='训练准确率')
plt.plot(history.history['val_accuracy'], label='验证准确率')
plt.xlabel('训练轮数')
plt.ylabel('准确率')
plt.legend()
plt.show()

# 8. 用模型做预测（选一张测试集图片演示）
import numpy as np
# 选第0张测试图片
test_image = x_test[0]
# 增加维度（模型预测需要批量维度，即使只有一张图片）
test_image = np.expand_dims(test_image, axis=0)
# 预测
predictions = model.predict(test_image)
# 取概率最大的类别作为预测结果
predicted_label = np.argmax(predictions)
true_label = y_test[0]

print(f"\n预测结果：{predicted_label}，真实标签：{true_label}")
# 显示这张图片
plt.imshow(x_test[0].reshape(28, 28), cmap='gray')
plt.title(f'Predicted: {predicted_label}, True: {true_label}')
plt.show()
#test git