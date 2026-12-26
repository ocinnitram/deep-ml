import copy
import math
import torch
import torch.nn as nn
import torch.nn.functional as F


def preflight(model, x, y, num_classes, steps=100, lr=0.01, init_tol=0.3, overfit_target=0.05):
    """Run the shape, init-loss and overfit-one-batch checks; return the report dict."""
    
    out_keys = ["shape_ok","init_loss", "expected_init_loss", "init_loss_ok", "trainable_params", "overfit_ok"] 
    
    out = dict.fromkeys(out_keys)

    trained = copy.deepcopy(model)
    trained.eval()

    with torch.no_grad():
        logits = trained(x)

    expected_init_loss = math.log(num_classes)
    out["expected_init_loss"] = round(expected_init_loss, 3)

    out["trainable_params"] = (sum(p.numel() for p in model.parameters() if p.requires_grad))

    if logits.shape != (y.shape[0], num_classes):
        out["shape_ok"] = False
        out["init_loss"] = None
        out["init_loss_ok"] = False
        out["overfit_ok"] = False

        return out
    else:
        out["shape_ok"] = True


        init_loss = F.cross_entropy(logits, y).item()
        out["init_loss"] = round(init_loss, 3)
        out["init_loss_ok"] = abs(init_loss - expected_init_loss) <= init_tol
        if out["trainable_params"] ==0:                              
            out["overfit_ok"] = False
            return out

    opt = torch.optim.Adam(trained.parameters(), lr=lr)
    
    for _ in range(steps):
        opt.zero_grad()
        loss = F.cross_entropy(trained(x), y)
        loss.backward()
        opt.step()

    with torch.no_grad():
        final_loss = F.cross_entropy(trained(x),y)
    
        out["overfit_ok"] = (final_loss < overfit_target).item()

    return out