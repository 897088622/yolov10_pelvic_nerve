import torch
from ultralytics import YOLOv10
# model = YOLOv10('runs/detect/train7/weights/best.pt')
# result=model.predict(source='F:/weichang/images/test',conf=0.05,verbose=True,save=True)
# # model.export(format='onnx')
# # results = model(task='detect', mode='predict', source='C:\\Users\\Administrator\\Downloads\\Misc\d4720ed1eae37f0fd20a15bacf18a657.jpg', line_width=3, show=True, save=True, device='cpu')

# print("===========  onnx =========== ")
#
# model = model.fuse()
# dummy_input = torch.randn(1, 3, 640, 640)
# input_names = ["data"]
# output_names = ["reg1", "cls1", "reg2", "cls2", "reg3", "cls3"]
# torch.onnx.export(model, dummy_input, "C:\\Users\\Administrator\\Downloads\\Compressed\\yolov10-main\yolov10n.onnx", verbose=False,
#                           input_names=input_names, output_names=output_names, opset_version=11)
# print("======================== convert onnx Finished! .... ")

# yolo predict model='C:/Users/Administrator/Downloads/Compressed/yolov10-main/runs/detect/train5/weights/best.pt' source='G:/weichang/images/test' half conf=0.05




