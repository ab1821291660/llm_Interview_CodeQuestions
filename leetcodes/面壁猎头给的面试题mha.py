import torch
import torch.nn as nn
import torch.nn.functional as F
from torch import Tensor


                # class MultiHeadCrossAttention(nn.Module):
                #     def __init__(self, d_model: int, num_heads: int):
                #         ...
                #
                #     def forward(self, query: Tensor, key: Tensor, value: Tensor, mask: Tensor = None) -> Tensor:
                #         ...
import torch
import torch.nn as nn
import torch.nn.functional as F
import math
class MultiHeadAttention(nn.Module):
    def __init__(self, d_model, num_heads):
        super(MultiHeadAttention, self).__init__()
        self.num_heads = num_heads#12
        self.d_model = d_model#768
        assert d_model % self.num_heads == 0
        self.d_k = d_model // self.num_heads#64
        self.W_q = nn.Linear(d_model, d_model)
        self.W_k = nn.Linear(d_model, d_model)
        self.W_v = nn.Linear(d_model, d_model)
        self.W_o = nn.Linear(d_model, d_model)
    def scaled_dot_product_attention(self, Q, K, V, mask=None):
        batch_size = Q.size(0)
        K_length = K.size(-2)
        QK = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(self.d_k)##===================================
        # Apply the mask
        if mask is not None:
            QK = QK.masked_fill(mask.to(QK.dtype) == 0, float('-inf'))##===================================
        weights = F.softmax(QK, dim=-1)##===================================
        attention = torch.matmul(weights, V)##===================================
        return attention, weights




    def split_heads(self, x, batch_size):
        return x.view(batch_size, -1, self.num_heads, self.d_k).transpose(1, 2)
    def forward(self, q, k, v, mask=None):
        batch_size = q.size(0)
        q = self.W_q(q)
        k = self.W_k(k)
        v = self.W_v(v)
        q = self.split_heads(q, batch_size)
        k = self.split_heads(k, batch_size)
        v = self.split_heads(v, batch_size)


        scores, weights = self.scaled_dot_product_attention(q, k, v, mask)##===================================


        concat = scores.transpose(1, 2).contiguous().view(batch_size, -1, self.d_model)
        output = self.W_o(concat)
        return output, weights
if __name__ == "__main__":
    attention =  MultiHeadAttention(768,12)
            # q = torch.randn(1, 12,11, 64)
            # k = torch.randn(1, 12,11, 64)
            # v = torch.randn(1, 12,11, 64)
            # mask = None##mask = torch.zeros(batch, 11, 11).bool()
            # attn, weights = attention.scaled_dot_product_attention(q, k, v, mask=mask)
            # print(attn.shape)##torch.Size([1, 12, 11, 64])
            # print(weights.shape)##torch.Size([1, 12, 11, 11])
    q = torch.randn(1,11, 768)
    k = torch.randn(1,11, 768)
    v = torch.randn(1,11, 768)
    mask = None##mask = torch.zeros(batch, 11, 11).bool()
    attn, weights = attention(q, k, v, mask=mask)
    print(attn.shape)##torch.Size([1, 11, 768])
    print(weights.shape)##torch.Size([1, 12, 11, 11])
                # class ScaledDotProductAttention(nn.Module):
                #     def __init__(self, scale):
                #         super().__init__()
                #         self.scale = scale
                #         self.softmax = nn.Softmax(dim=2)
                #     def forward(self, q, k, v, mask=None):
                #         u = torch.bmm(q, k.transpose(1, 2))  # 1.Matmul
                #         u = u / self.scale  # 2.Scale
                #         if mask is not None:
                #             u = u.masked_fill(mask, -np.inf)  # 3.Mask
                #         attn = self.softmax(u)  # 4.Softmax
                #         output = torch.bmm(attn, v)  # 5.Output
                #         return attn, output
                # if __name__ == "__main__":
                #     n_q, n_k, n_v = 2, 4, 4
                #     d_q, d_k, d_v = 128, 128, 64
                #     q = torch.randn(batch, n_q, d_q)
                #     k = torch.randn(batch, n_k, d_k)
                #     v = torch.randn(batch, n_v, d_v)
                #     mask = torch.zeros(batch, n_q, n_k).bool()
                #     attention = ScaledDotProductAttention(scale=np.power(d_k, 0.5))
                #     attn, output = attention(q, k, v, mask=mask)
                #     print(attn)
                #     print(output)




