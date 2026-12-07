import yaml
with open("config.yaml", encoding="utf-8") as tep:
    c = yaml.safe_load(tep)
print(c["app"]["ten"])
print(c["app"]["muc_dat"])
