import json

with open('c:/xampp/src/SKRIPSI/empirical_results.json') as f:
    d = json.load(f)

for target, tdata in d['all_targets_results'].items():
    print('================================================================')
    print('TARGET:', tdata['name'])
    print('Classes:', tdata['classes'])
    print('Train dist before:', tdata['train_dist_before'])
    print('Train dist after SMOTE:', tdata['train_dist_after'])
    print('Test dist:', tdata['test_dist'])
    print('================================================================')
    for sc_name, sc_data in tdata['scenarios'].items():
        print(' ', sc_name)
        for m_name, m_metrics in sc_data.items():
            cv_f1 = f"{m_metrics['cv_f1_macro_mean']:.4f} +/- {m_metrics['cv_f1_macro_std']:.4f}"
            cv_acc = f"{m_metrics['cv_accuracy_mean']:.4f} +/- {m_metrics['cv_accuracy_std']:.4f}"
            t_acc = f"{m_metrics['test_accuracy']:.4f}"
            t_prec = f"{m_metrics['test_precision_macro']:.4f}"
            t_rec = f"{m_metrics['test_recall_macro']:.4f}"
            t_f1 = f"{m_metrics['test_f1_macro']:.4f}"
            t_roc = f"{m_metrics['test_roc_auc_ovr']:.4f}" if m_metrics['test_roc_auc_ovr'] is not None else "N/A"
            print(f"    {m_name:<18} | CV Acc: {cv_acc} | CV F1: {cv_f1} | Test Acc: {t_acc} | Prec: {t_prec} | Rec: {t_rec} | F1: {t_f1} | ROC: {t_roc}")
