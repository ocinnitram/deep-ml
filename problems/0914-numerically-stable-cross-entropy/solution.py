import torch

def cross_entropy(logits, targets):
    # TODO: numerically stable mean cross-entropy
    
    logsoftmax = logits - torch.logsumexp(logits, dim=1, keepdim=True)

    pcorrect = logsoftmax.gather(dim=1, index=targets.unsqueeze(1))

    ce_loss = -1/logits.size(0) * torch.sum(pcorrect)

    return ce_loss
