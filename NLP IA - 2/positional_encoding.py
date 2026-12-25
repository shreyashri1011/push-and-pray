import torch 
import torch.nn as nn
class PosEnc(nn.Module):
  def __init__ (self,max_len,dim):
    super().__init__()
    self.emb=nn.Embedding(max_len,dim)
  def forward(self,x):
    pos=torch.arange(x.size(1),device=x.device).unsqueeze(0)
    p_emb=self.emb(pos)
    print("pos embed : ",p_emb[0,0,:5])
    return x+p_emb
x=torch.randn(2,8,16)
out=PosEnc(100,16)(x)
print("Input shape: ",x.shape)
print("output shape :",out.shape)
print("Before : ",x[0,0,:5])
print("After : ",out[0,0,:5])
