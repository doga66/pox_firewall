# POX Firewall Controller

Bu proje, POX SDN kontrolcüsü üzerinde çalışan basit bir firewall uygulamasıdır.

## Çalıştırma
1. POX'u başlat:
./pox.py log.level --DEBUG openflow.of_01 --port=6633 firewall

2. Mininet'i başlat:
sudo mn --topo single,3 --controller=remote,ip=127.0.0.1,port=6633 --mac

3. Test:
h1 ping h2   # engellenmiş
h1 ping h3   # çalışıyor
