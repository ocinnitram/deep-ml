import torch

def clip_grad_norm(parameters, max_norm: float) -> float:
    # TODO: compute total grad norm, scale in-place if it exceeds max_norm, return original norm
    
    g = [p.grad for p in parameters if p.grad is not None]
    p_norm = torch.stack([x.detach().norm() for x in g])
    total_norm = torch.sqrt(torch.sum(p_norm**2))
    
    scale = torch.clamp(max_norm / total_norm, max=1.0)
    torch._foreach_mul_(g, scale)

    return total_norm.item()

