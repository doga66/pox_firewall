from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ipv4, icmp, ethernet

log = core.getLogger()

# Engellenecek hostlar (örnek: h1 <-> h2)
BLOCKED = [("10.0.0.1", "10.0.0.2"), ("10.0.0.2", "10.0.0.1")]

def _handle_PacketIn(event):
    packet = event.parsed
    if not packet.parsed:
        return

    ip = packet.find('ipv4')
    if ip:
        src = ip.srcip.toStr()
        dst = ip.dstip.toStr()

        # Eğer bloklanacaksa: ICMP drop
        if (src, dst) in BLOCKED and packet.find('icmp'):
            log.info("FIREWALL: %s -> %s ICMP DROP" % (src, dst))
            return  # hiçbir şey yapma (drop)

    # Engellenmeyen paketler için FLOW kuralı yaz
    msg = of.ofp_flow_mod()
    msg.match = of.ofp_match.from_packet(packet, event.port)
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
    msg.data = event.ofp
    event.connection.send(msg)

def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("Firewall controller running...")
